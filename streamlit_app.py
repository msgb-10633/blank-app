import streamlit as st

# 페이지 제목 설정
st.title("📦 배송비 안내 프로그램")
st.markdown("---")

# 1. 사용자 입력 받기
# 라디오 버튼을 이용해 회원 여부 확인 (기본값 '아니오')
member_status = st.radio("정기 회원입니까?", ("예", "아니오"), index=1)

# 주문 금액 입력 받기 (원 단위, 천 원 단위로 증감 가능)
total = st.number_input("주문 금액은 얼마입니까? (원)", min_value=0, step=1000, value=0)

st.markdown("---")

# 2. 배송비 계산 및 결과 출력 조건문
if total > 0:  # 금액이 입력되었을 때만 계산 결과 보여주기
    if member_status == "예":
        st.success("✨ 정기회원으로 배송비가 면제됩니다.")
        # total은 변함 없음
    else:
        st.info("🚚 배송비 3,000원이 부과됩니다.")
        total += 3000

    # 3. 최종 결제 금액 출력
    st.subheader(f"💰 총 결제 금액: :blue[{total:,}]원")
else:
    st.caption("주문 금액을 입력하시면 총 결제 금액이 계산됩니다.")