import pandas as pd
import streamlit as streamlit  # 일반적인 관례에 따라 st로 사용하려면 import streamlit as st 로 수정하셔도 됩니다.
import streamlit as st

# 웹 페이지 제목 설정
st.title("🛒 편의점 행사별 가성비 비교기")
st.markdown("상품 가격을 입력하면 어떤 행사가 가장 유리한지 계산해 줍니다.")

# 1. 입력값 받기 (st.number_input 활용)
price = st.number_input(
    "상품의 원래 가격을 입력하세요 (원):", min_value=0, value=3000, step=100
)

# 계산 로직
if price > 0:
    events = ["1+1", "2+1", "30%할인"]
    results = []

    for event in events:
        if event == "1+1":
            unit_price = price / 2
        elif event == "2+1":
            unit_price = (price * 2) / 3  # 오타 수정 (곱셈 연산자 추가)
        elif event == "30%할인":
            unit_price = price * 0.7  # 오타 수정 (곱셈 연산자 추가)
        results.append([event, unit_price])

    # 가장 유리한 행사 찾기 로직
    best_event = results[0]
    for event, unit_price in results:
        if unit_price < best_event[1]:
            best_event = [event, unit_price]

    st.divider()  # 시각적 구분을 위한 선 추가

    # 2. 결과 출력 (st.dataframe 및 st.columns 활용)
    st.subheader("📊 행사별 개당 가격 결과")

    # 출력을 위해 데이터프레임으로 변환
    df_results = pd.DataFrame(results, columns=["행사 종류", "개당 가격(원)"])
    # 소수점 둘째 자리까지 깔끔하게 포맷팅
    df_results["개당 가격(원)"] = df_results["개당 가격(원)"].map("{:,.2f}원".format)

    # 화면에 표 형태로 출력
    st.dataframe(df_results, use_container_width=True)

    # 3. 가장 유리한 행사 출력 (st.success 활용)
    st.subheader("🏆 추천 행사")
    st.success(
        f"가장 유리한 행사는 **{best_event[0]}** 입니다! (개당 {best_event[1]:,.2f}원)"
    )

else:
    st.info("가격을 입력하시면 계산이 시작됩니다.")