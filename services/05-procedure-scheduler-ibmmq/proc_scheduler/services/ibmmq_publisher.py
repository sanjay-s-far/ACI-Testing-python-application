import json
import logging

from django.conf import settings

logger = logging.getLogger(__name__)


class IBMMQPublisher:
    def __init__(self):
        self.host = settings.IBM_MQ_HOST
        self.port = settings.IBM_MQ_PORT
        self.queue_manager = settings.IBM_MQ_QUEUE_MANAGER
        self.channel = settings.IBM_MQ_CHANNEL
        self.queue = settings.IBM_MQ_QUEUE
        self.user = settings.IBM_MQ_USER
        self.password = settings.IBM_MQ_PASSWORD
        self.mock_mode = settings.IBM_MQ_MOCK_MODE

    def publish_status(self, order_id: str, status: str, message: str = "") -> None:
        payload = json.dumps({
            "order_id": order_id,
            "status": status,
            "message": message,
        }).encode("utf-8")

        if self.mock_mode:
            logger.info("Mock IBM MQ publish: order=%s status=%s", order_id, status)
            return

        import pymqi

        conn_info = f"{self.host}({self.port})"
        cd = pymqi.CD()
        cd.ChannelName = self.channel.encode()
        cd.ConnectionName = conn_info.encode()
        cd.ChannelType = pymqi.CMQC.MQCHT_CLNT
        cd.TransportType = pymqi.CMQC.MQXPT_TCP

        sco = pymqi.SCO()
        qmgr = pymqi.QueueManager(None)
        qmgr.connect_with_options(
            self.queue_manager,
            opts=pymqi.CMQC.MQCNO_HANDLE_SHARE_NO_BLOCK,
            cd=cd,
            sco=sco,
            user=self.user,
            password=self.password,
        )
        try:
            queue = pymqi.Queue(qmgr, self.queue)
            queue.put(payload)
            queue.close()
            logger.info("Published status for order %s to IBM MQ", order_id)
        finally:
            qmgr.disconnect()
