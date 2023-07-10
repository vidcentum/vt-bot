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

import json
from queue import Queue
from typing import Dict
import os
import sys


current_dir = os.getcwd()
relative_path = os.path.join(current_dir, "../../")
sys.path.append(relative_path)

from config.config_helper import get_config

class VtContextMiner:
    def __init__(self, queue_collection: Dict[str, Queue], logger):
        self.myQ: Queue = queue_collection[get_config("VtContextMinerStr")]
        self.dtQ: Queue = queue_collection[get_config("VtInferenceEngineStr")]
        self.logger_ = logger

    def miner(inputStr):
        #extract context
        return inputStr

    def json_string(json_object):
        return json_object

    def run(self):

        if (self.myQ == None or self.dtQ == None):
            #exception for uninitialised queues
            return
            

        while True:
            # m is a JSON (string)
            m_sz = self.myQ.get()

            try:
                # Perform message manipulation or processing here
                m_j = json.load(m_sz)

                # Assuming json_string() is defined elsewhere
                mm_sz = self.json_string(m_j)

                # M_sz is JSON (Schema.org)
                M_sz = self.miner(mm_sz)

                self.dtQ.put_nowait(M_sz)

            except Exception as exception:
                self.logger_.exception(exception)

            finally:
                pass




