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
from config import settings

logger_ = logging.getLogger('vtBotLogger')


def create_zulip_client():
    # Pass the path to your zuliprc file here.
    z_client = zulip.Client(config_file=settings.Config['vt_zulip']['conf'])
    logger_.info('Zulip client created :: ' + settings.Config['vt_zulip']['conf'])
    return z_client


client = create_zulip_client()
#Send a stream message
def send_stream_message(stream_name, topic, content):

    request = {
        "type": "stream",
        "to": stream_name,
        "topic": topic,
        "content": content,
    }
    result = client.send_message(request)
    logging.warning(result)
    return result

#Send a direct message
def send_direct_message(user_id, message_content):

    request = {
        "type": "private",
        "to": [user_id],
        "content": message_content,
    }
    result = client.send_message(request)
    logging.warning(result)
    return result

#Edit a message
def edit_message(message_id, new_content):

    request = {
        "to": [message_id],
        "content": new_content,
    }
    result = client.update_message(request)
    logging.warning(result)
    return result

