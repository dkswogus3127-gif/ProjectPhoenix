from PyQt5.QAxContainer import QAxWidget
from PyQt5.QtCore import QEventLoop


class Kiwoom(QAxWidget):

    def __init__(self):
        super().__init__()

        self.setControl("KHOPENAPI.KHOpenAPICtrl.1")

        self.OnEventConnect.connect(self.login_event)
        self.OnReceiveTrData.connect(self.receive_tr_data)

        self.login_event_loop = QEventLoop()
        self.tr_event_loop = QEventLoop()

        print("OpenAPI 연결 완료")

    def login(self):
        print("로그인 요청")
        self.dynamicCall("CommConnect()")
        self.login_event_loop.exec_()

    def login_event(self, err_code):
        if err_code == 0:
            print("로그인 성공!")
        else:
            print("로그인 실패")

        self.login_event_loop.exit()

    def get_accounts(self):
        return self.dynamicCall("GetLoginInfo(QString)", "ACCNO")

    def get_code_list(self, market):
        code_list = self.dynamicCall(
            "GetCodeListByMarket(QString)",
            market
        )
        return code_list.split(";")

    def get_master_code_name(self, code):
        return self.dynamicCall(
            "GetMasterCodeName(QString)",
            code
        )

    def receive_tr_data(
        self,
        screen_no,
        rqname,
        trcode,
        recordname,
        prev_next,
        data_len,
        err_code,
        msg1,
        msg2
    ):
        print("TR 수신:", rqname)
        self.tr_event_loop.exit()