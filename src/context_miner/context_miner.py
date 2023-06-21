import json

class VtContextMiner:
    def init(self, queue_collection):
        self.myQ = queue_collection["VtContextMiner"]
        self.dtQ = queue_collection["VtInferenceEngine"]

    def miner(inputStr):
        #extract context

    def json_string(json_object):
        #Get string from json object

    def run(self):
        while True:
            # m is a JSON (string)
            m_sz = self.myQ.read()

            # Perform message manipulation or processing here
            m_j = json.load(m_sz)

            # Assuming json_string() is defined elsewhere
            mm_sz = self.json_string(m_j)

            # M_sz is JSON (Schema.org)
            M_sz = self.miner(mm_sz)

            self.dtQ.asyncSend(M_sz)
