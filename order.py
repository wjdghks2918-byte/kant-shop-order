# 쇼핑몰 주문 처리기
# TODO를 1번부터 순서대로 채워 보세요. 자세한 설명은 문제.md에 있습니다.

products = {
    "키보드": {"price": 30000, "stock": 5},
    "마우스": {"price": 15000, "stock": 3},
    "모니터": {"price": 200000, "stock": 2},
    "이어폰": {"price": 50000, "stock": 4},
}


orders = [
    {"id": 1, "name": "철수", "items": {"키보드": 1, "마우스": 2}},
    {"id": 2, "name": "영희", "items": {"모니터": 1}},
    {"id": 3, "name": "민수", "items": {"마우스": 2, "이어폰": 1}},
    {"id": 4, "name": "철수", "items": {"이어폰": 2}},
    {"id": 5, "name": "지수", "items": {"모니터": 2, "키보드": 1}},
    {"id": 6, "name": "영희", "items": {"키보드": 2, "마우스": 1}},
]

print("=== 1. 주문별 금액 ===")
# TODO 1. 주문마다 금액(가격 x 수량의 합)을 구해 출력하세요.

for order in orders: #주문목록에서 주문마다
    #print(order["items"].items()) 이렇게하니 키값과 벨류값이 같이나온다 딕셔너리에 keys는 키값만 나옴
    total = 0
    
    for item, count in order["items"].items():  #키와 벨류 같이 해서 각각 item과 count로 지정
        price = products[item]["price"] # 가격을 프로덕트에 위에서 지정한 아이템값을 찾아 프라이스 벨류값을 찾아감
        total += price * count # 합계를 만들어 위에 위에서 나온 키값을 찾은 가격에 찾은 카운터 값을 곱함
    
    print(f'{order["id"]}번 주문 ({order["name"]}): {total}원') #포맷으로 바꿔야할 값만 {}지정

print("=== 2. 할인 적용 ===")
# TODO 2. 주문 금액이 100,000원 이상이면 10% 할인한 금액을,
#         아니면 원래 금액을 출력하세요.

for order in orders: #1번 for문에서 명령어가 종료 // 연결되는 것이 아닌 따로 배치
    total = 0

    for item, count in order["items"].items(): #order를 사용하려면 todo1은 끝났으니 다시
            price = products[item]["price"]
            total += price * count

    if total >= 100000:
        amount = (int(total * 0.9)) #튜터님이 알려주신대로 int는 안에 배치

    else:
            amount = total

    print(f"{order["id"]}번 주문 ({order["name"]}): {amount}원") #amount로 교체

print("=== 3. 상품별 주문 수량 ===")
counts = {}  # 예: {"키보드": 4, ...}
# TODO 3. 상품별로 주문된 수량을 모두 더해 counts에 저장하고 출력하세요.


print("=== 4. 고객별 총 주문액 ===")
totals = {}  # 예: {"철수": 160000, ...}
# TODO 4. 고객별로 주문 금액(할인 전)을 모두 더해 totals에 저장하고 출력하세요.


print("=== 5. 주문액 순위 ===")
ranked = []  # 이미 순위를 출력한 고객 이름
# TODO 5. totals를 이용해 총 주문액이 큰 순서로 고객을 출력하세요.


print("=== 6. 주문 처리 ===")
# TODO 6. 1번 주문부터 재고를 확인하며 처리하세요.
#         모든 상품의 재고가 충분하면 재고를 줄이고 "성공"을,
#         하나라도 부족하면 재고를 그대로 두고 "취소"를 출력하세요.


print("=== 7. 남은 재고 ===")
# TODO 7. 주문 처리가 끝난 뒤 상품별로 남은 재고를 출력하세요.


  #for t in f"[orders:"items"]*[produsts:"price"]원"
     #for item, count in order["items"].items():
       # price = products[item]["price"]
       # total += price * count