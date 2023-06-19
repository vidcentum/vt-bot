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
import json
from src.ui_connectors.vt_zulip.message_handlers import create_zulip_client

logger_ = logging.getLogger('vtBotLogger')
client = create_zulip_client()


# Add an emoji reaction
def add_emoji(message_id, emoji_name):
    if client is None:
        logging.error("Failed to create Zulip client")
        return

    request = {
        "message_id": [message_id],
        "emoji_name": emoji_name,
    }
    result = client.add_reaction(request)
    if result["result"] == "success":
        logging.info("Reaction added successfully")
    else:
        logging.warning(result)

    return result


# Remove an emoji reaction
def remove_emoji(message_id, emoji_name):
    if client is None:
        logging.error("Failed to create Zulip client")
        return
    request = {
        "message_id": [message_id],
        "emoji_name": emoji_name,
    }
    result = client.remove_reaction(request)
    if result["result"] == "success":
        logging.info("Reaction removed successfully")
    else:
        logging.warning(result)

    return result

