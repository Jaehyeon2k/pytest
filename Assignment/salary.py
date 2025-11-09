import pandas as pd
import matplotlib.pyplot as plt

# 한글 깨짐 방지
plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

# 엑셀 읽기 - 헤더 2줄 처리
df = pd.read_excel("연령대별_소득.xlsx", sheet_name="데이터", header=[0,1])

# 데이터 미리보기
print("----------------")
print(df.head())

df.columns = df.columns.droplevel(0)   # 위쪽 '평균소득' 제거 → 연령대만 남김

# '시점' 컬럼은 그대로 사용
years = df['시점']
age = df.columns[1:]  # 시점을 제외한 나머지 연령대들 

plt.figure(figsize=(15,6))
bar_width = 0.13
x = range(len(years))

# 막대 그래프 크기 및 위치 지정
for i, age in enumerate(age):
    plt.bar([p + i*bar_width for p in x], df[age], width=bar_width, label=age)

# 눈금 위치 지정 연령대별 막대 가운데로 지정
plt.xticks([p + bar_width*len(age)/2.4 for p in x], years)

plt.title("연령대별 평균소득 변화")
plt.xlabel("연도")
plt.ylabel("평균소득(만원)")
plt.legend()
plt.tight_layout()
plt.show()
