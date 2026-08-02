from PyQt5.QtWidgets import QApplication
from kiwoom import Kiwoom
from collector import Collector
import sys

app = QApplication(sys.argv)

kiwoom = Kiwoom()
collector = Collector(kiwoom)


def login_complete(err_code):
    if err_code == 0:

        print("========== 로그인 완료 ==========")

        accounts = kiwoom.get_accounts()
        print("계좌:", accounts)

        kospi = kiwoom.get_code_list("0")
        print("코스피:", len(kospi))

        samsung = "005930"
        print("종목명:", kiwoom.get_master_code_name(samsung))


kiwoom.OnEventConnect.connect(login_complete)

kiwoom.login()

app.exec_()