""" 과제 01 _ 매표기
"""

나이=input("나이를 입력해주세요 :").strip()
시간=input("시간를 입력해주세요 :").strip()


if not 나이.isdigit():
    print("나이 표기 오류입니다.")
elif int(나이)>120:
    print("나이 표기 오류입니다.")
elif not 시간.isdigit() :
    print("시간 표기 오류입니다.")
elif 24<=int(시간):
     print("시간을 0~24 이내로 표기해주세요.")
else:
    if 0<=int(나이)<=6:
        결과 = "영유아"
        가격 = 0
    elif 7 <= int(나이) <= 12:
        결과 = "어린이"
        가격 = 7000
    elif 13 <= int(나이) <=18:
        결과 = "청소년"
        가격 = 9000
    elif 19 <= int(나이) <= 64:
        결과 = "일반"
        가격 = 12000
    elif 65<= int(나이) <= 120:
        결과 = "경로"
        가격 = 6000
    if 0<=int(시간)<=9:
            할인=int(가격 *0.2)
    elif 9<int(시간)<24:
            할인= 0

    print("="*30)
    print("     한빛시네마 입장권")
    print("-"*30)
    print(f"관람객      : {결과} ({나이})")
    print(f"상영 시각   : {시간}시")
    print(f"기본 요금   : {가격:,}원")
    print(f"조조 할인   : -{할인:,}원")
    print("-"*30)
    총합=가격-할인
    print(f"결제 금액   : {총합:,}원")
    print("="*30)


    print()
    print("-도전과제-")
    print("="*30)
    print("     한빛시네마 입장권")
    print("-"*30)
    print(f"관람객      : {결과} ({나이})")
    print(f"상영 시각   : {시간}시")
    print(f"기본 요금   : {가격:,}원")
    print(f"조조 할인   : -{할인:,}원")
    print("-"*30)
    if 0<=int(시간)<=9:
        print(f"결제 금액   : {int(가격*0.8):,}원")
    else:  
        print(f"결제 금액   : {가격:,}원")
    print("="*30)