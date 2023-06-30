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

from queue import Queue
from logging import Logger
import sys
import os
# importing the config file using relative paths
current_dir = os.getcwd()
relative_path = os.path.join(current_dir, "../../")
sys.path.append(relative_path)
from config.settings import Config

class VtInferenceEngine():
    
    def __init__(self, queue_collection: dict[str, Queue], logger: Logger):

        # this is the logger object instantiated in the main file and passed to the stub
        self.logger_ = logger
        
        # TODO create a config file with all of the relevant names for the queues and then read from the config file instead of hardcoding the names

        # this Queue object will be receiving context from the Context Miner
        self.VtInferenceEngine_Q_ = queue_collection[Config['VtInferenceEngineStr']]

        # this Queue object will be used to send objects to the Zulip Driver
        self.VtZulipDriver_Q_ = queue_collection[Config['VtZulipDriverStr']]

        self.logger_.info("VtInferenceEngine successfully constructed")
        
        
    def run(self):

        # checking if the queues have been initialised before proceeding and raising an error if they haven't been initialised appro
        if not (isinstance(self.VtInferenceEngine_Q_, Queue) and isinstance(self.VtZulipDriver_Q_, Queue)):
            self.logger_.error("Queue objects incorrectly initialised")
            raise ValueError("Queue objects incorrectly initialised")
        
        self.logger_.info("Queues correctly initialised, entering execution loop")

        while True:

            # using a blocking get function to receive input from the context miner through the queue
            context = self.VtInferenceEngine_Q_.get()
            self.logger_.info("Context collected")

            """
            some processing starts here, for now we are returning the context as is to the zulip driver
            """
            processed_output = context
            """
            some processing ends here, for now we are returning the context as is to the zulip driver
            """

            # send the processed data to the zulip driver
            self.VtZulipDriver_Q_.put_nowait(processed_output)
            self.logger_.info("Output sent")