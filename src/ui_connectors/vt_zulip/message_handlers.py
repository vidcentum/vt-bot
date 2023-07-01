"""
# /*==========================LICENSE NOTICE==========================*/
# /*
# * Copyright (c) 2023 Vidcentum. India.
# * License: MIT. Refer to LICENSE file of the software package.
# * Email: support@vidcentum.com
# * Website: https://vidcentum.com
# */
# /* MIT License
#
#  Copyright (c) 2023 Vidcentum
#
#  Permission is hereby granted, free of charge, to any person obtaining a copy
#  of this software and associated documentation files (the "Software"), to deal
#  in the Software without restriction, including without limitation the rights
#  to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
#  copies of the Software, and to permit persons to whom the Software is
#  furnished to do so, subject to the following conditions:
#
#  The above copyright notice and this permission notice shall be included in all
#  copies or substantial portions of the Software.

#  THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
#  IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
#  FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
#  AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
#  LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
#  OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
#  SOFTWARE.
# */
# /*========================END LICENSE NOTICE========================*/
"""
import logging
import zulip
import sched
import time
import json
from src.bot.message_interface.action_message import direct_message_action
from src.bot.message_interface.action_message import stream_message_action
from src.bot.message_interface.action_message import edit_message_action
from src.bot.message_interface.action_message import get_message_action
from src.bot.message_interface.action_message import get_all_message_action
from config import settings
from config.settings import Config
from typing import Dict, Any


logger_ = logging.getLogger('vtBotLogger')


def create_zulip_client():
    # Pass the path to your zuliprc file here.
    z_client = zulip.Client(config_file=settings.Config['vt_zulip']['conf'])
    logger_.info('Zulip client created :: ' + settings.Config['vt_zulip']['conf'])
    return z_client


client = create_zulip_client()


# Conversion to schema.org json format
def convert_to_schemaorg(messages: Dict[str, Any]) -> Dict[str, Any]:
    formatted_messages = []
    for message in messages['messages']:
        formatted_message = {
            "@context": "https://schema.org",
            "@type": "Message",
            "sender": message['sender_email'],
            "dateSent": message['timestamp'],
            "subject": message['subject'],
            "content": message['content'],
            "stream": message['display_recipient'],
            "id": message['id'],
        }
        formatted_messages.append(formatted_message)
    return {
        "@context": "https://schema.org",
        "@type": "DiscussionForumPosting",
        "messages": formatted_messages
    }


class VtZulipDriver:

    """
    VtZulipDriver is a driver class for interacting with the Zulip chat platform, providing methods to fetch, send, and
    edit messages. It uses a scheduler to periodically fetch new messages and passes valid messages to a context miner
    queue.
    """

    def __init__(self, queue_collection, logger):
        self.logger_ = logger
        self.zulip_driver_queue = queue_collection[Config['VtZulipDriverStr']]
        self.context_miner_queue = queue_collection[Config['VtContextMinerStr']]
        self.scheduler = sched.scheduler(time.time, time.sleep)
        self.last_fetched_message_id = 0  # Initialize the last fetched message ID

        # Start the periodic timer for fetching messages
        self.time_handler()

    def time_handler(self):

        self.run()

        # Schedule the next message fetch after 5 minutes
        self.scheduler.enter(30, 1, self.time_handler)

        # Run the scheduler
        self.scheduler.run()

    def run(self):
        try:
            # Get messages from Zulip since the last fetched message ID
            messages = self.get_all_messages(self.last_fetched_message_id)
            if not messages:
                self.logger_.info("No new messages found.")

            # Pass valid messages to the context miner queue
            for message in messages:
                try:
                    json_message = json.loads(message)
                    self.context_miner_queue.put_nowait(json_message)
                except ValueError:
                    self.logger_.warning(f"Ignoring malformed JSON message: {message}")

            if messages:
                # Update the last fetched message ID
                last_message = messages[-1]
                self.last_fetched_message_id = last_message['id']

        except Exception as e:
            self.logger_.error(f"Error occurred while fetching messages: {str(e)}")

    # Retrieves a specified number of messages from all senders and streams, starting from the last fetched message ID,
    # and returns the result in a specific format
    @staticmethod
    def get_all_messages(last_fetched_message_id: int, num_messages: int = 100) -> [Dict[str, Any]]:
        if client is None:
            logging.error("Failed to create Zulip client")
            return {}
        logging.info(f"Fetching {num_messages} messages from all senders and streams")
        # Get the last 'num_messages' from all senders and streams after the last fetched message ID
        request: Dict[str, Any] = {
            "anchor": "newest",
            "num_before": num_messages,
            "num_after": 0,
            "narrow": [],
            "use_first_unread_anchor": True,
            "last_fetched_message_id": last_fetched_message_id
        }
        result = client.get_messages(request)
        if result["result"] == "success":
            logging.info(f"Successfully fetched {len(result['messages'])} messages")
        else:
            logging.warning(result)
        result_json = get_all_message_action.VtGetAllMessagesAction().to_json()
        return result_json

    # Sends a stream message using the Zulip client with the provided stream name, topic, and content
    @staticmethod
    def send_stream_message(stream_name, topic, content):

        if client is None:
            logging.error("Failed to create Zulip client")
            return

        request = {
            "type": "stream",
            "to": stream_name,
            "topic": topic,
            "content": content,
        }
        result = client.send_message(request)
        if result["result"] == "success":
            logging.info("Stream message sent successfully")
        else:
            logging.warning(result)
        result_json = stream_message_action.VtStreamMessageAction().to_json()
        return result_json

    # Sends a direct message using the Zulip client to the specified user ID with the provided message content.
    @staticmethod
    def send_direct_message(user_id, message_content):
        if client is None:
            logging.error("Failed to create Zulip client")
            return

        request = {
            "type": "private",
            "to": [user_id],
            "content": message_content,
        }
        result = client.send_message(request)
        if result["result"] == "success":
            logging.info("Direct message sent successfully")
        else:
            logging.warning(result)
        result_json = direct_message_action.VtDirectMessageAction().to_json()
        return result_json

    # Edits a message using the Zulip client with the specified message ID and new content.
    @staticmethod
    def edit_message(message_id, new_content):
        if client is None:
            logging.error("Failed to create Zulip client")
            return

        request = {
            "to": [message_id],
            "content": new_content,
        }
        result = client.update_message(request)
        if result["result"] == "success":
            logging.info("Message edited successfully")
        else:
            logging.warning(result)

        result_json = edit_message_action.VtEditMessageAction().to_json()
        return result_json

    # Retrieves messages from the Zulip client sent by a specific sender to a particular stream, with an optional
    # limit on the number of messages
    @staticmethod
    def get_messages(sender: str, stream: str, num_messages: int = 100) -> Dict[str, Any]:
        if client is None:
            logging.error("Failed to create Zulip client")
            return {}
        logging.info(f"Fetching {num_messages} messages sent by '{sender}' to the stream '{stream}'")
        # Get the last 'num_messages' sent by 'sender' to the 'stream'
        request: Dict[str, Any] = {
            "anchor": "newest",
            "num_before": num_messages,
            "num_after": 0,
            "narrow": [
                {"operator": "sender", "operand": sender},
                {"operator": "stream", "operand": stream},
            ],
        }
        result = client.get_messages(request)
        if result["result"] == "success":
            logging.info(f"Successfully fetched {len(result['messages'])} messages")
        else:
            logging.warning(result)
        result_json = get_message_action.VtGetMessagesAction().to_json()
        return result_json


