from queue import Queue

class VtInferenceEngine():

    def __init__(self, queue_collection):
        self.VtInferenceEngine_Q_: Queue = queue_collection['DtStub']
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
