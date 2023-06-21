from queue import Queue
import logging

class VtInferenceEngine():

    def __init__(self, queue_collection: dict[str, Queue], logger):
        self.logger_ = logger
        
        # this Queue object will be receiving context from the Context Miner
        self.VtInferenceEngine_Q_: Queue = queue_collection['DtStub']

        # this Queue object will be used to send objects to the Zulip Driver
        self.VtZulipDriver_Q_: Queue = queue_collection['VtZulipDriver']

    def run(self):
        if (self.VtInferenceEngine_Q_==None or self.VtZulipDriver_Q_==None):
            # TODO handle exception for uninitialised queues
            return

        while True:
            context = self.VtInferenceEngine_Q_.get()
            # TODO logging
            # some processing happens here
            self.VtZulipDriver_Q_.put(context)