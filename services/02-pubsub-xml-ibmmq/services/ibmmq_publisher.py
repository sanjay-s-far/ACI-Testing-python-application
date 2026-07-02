import logging

from config import Config

logger = logging.getLogger(__name__)


class IBMMQPublisher:
    def __init__(self):
        self.config = Config()
        self._queue_manager = None

    def _connect(self):
        if self.config.IBM_MQ_MOCK_MODE:
            return None

        import pymqi

        conn_info = f"{self.config.IBM_MQ_HOST}({self.config.IBM_MQ_PORT})"
        cd = pymqi.CD()
        cd.ChannelName = self.config.IBM_MQ_CHANNEL.encode()
        cd.ConnectionName = conn_info.encode()
        cd.ChannelType = pymqi.CMQC.MQCHT_CLNT
        cd.TransportType = pymqi.CMQC.MQXPT_TCP

        sco = pymqi.SCO()
        qmgr = pymqi.QueueManager(None)
        qmgr.connect_with_options(
            self.config.IBM_MQ_QUEUE_MANAGER,
            opts=pymqi.CMQC.MQCNO_HANDLE_SHARE_NO_BLOCK,
            cd=cd,
            sco=sco,
            user=self.config.IBM_MQ_USER,
            password=self.config.IBM_MQ_PASSWORD,
        )
        return qmgr

    def publish(self, xml_payload: bytes) -> None:
        if self.config.IBM_MQ_MOCK_MODE:
            logger.info(
                "Mock IBM MQ publish to queue %s (%d bytes)",
                self.config.IBM_MQ_QUEUE,
                len(xml_payload),
            )
            return

        import pymqi

        qmgr = self._connect()
        try:
            queue = pymqi.Queue(qmgr, self.config.IBM_MQ_QUEUE)
            queue.put(xml_payload)
            queue.close()
            logger.info("Published %d bytes to IBM MQ queue %s", len(xml_payload), self.config.IBM_MQ_QUEUE)
        finally:
            if qmgr:
                qmgr.disconnect()
