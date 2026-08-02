class Collector:

    def __init__(self, kiwoom):
        self.kiwoom = kiwoom
        print("Collector 준비 완료")

    def collect_daily(self, code):
        print(f"{code} 일봉 요청 예정")