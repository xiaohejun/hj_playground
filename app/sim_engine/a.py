from pydispatch import dispatcher

metaKey = "moo"
metaKey1 = "foo"
MyNode = object()
event = {"sample": "event"}


def callback(event=None):
    """Handle signal being sent"""
    print("Signal received", event)


def callback1(event=None):
    """Handle signal being sent"""
    print("Signal received", event)


dispatcher.connect(callback, sender=MyNode, signal=metaKey)
# dispatcher.connect(callback1, sender=MyNode, signal=metaKey1)
dispatcher.send(metaKey, MyNode, event=event)
dispatcher.send(metaKey1, MyNode, event=event)
