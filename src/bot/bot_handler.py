from src.ui_connectors.vt_zulip import message_handlers
class VtZulipDriver:

    def __init__(self, event_queue, logger):
        self.event_queue = event_queue
        self.logger_ = logger
        self.timer = None

    def run1(self):
        #Write the code for getting all messages from zulip
        #And then pass it to cmq
        pass

    def run2(self):
        #read message from inference engine queue
        #send message back to zulip
        pass