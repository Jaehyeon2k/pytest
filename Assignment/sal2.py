import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 한글 
plt.rcParams['font.family'] = 'Gulim' 
# 엑셀 데이터 데이터프레임 변경
df = pd.read_excel("연령대별_소득.xlsx", sheet_name="데이터", header=[0,1])
df.columns = df.columns.droplevel(0)   # 위쪽 '평균소득' 제거 → 연령대만 남김
df = df.set_index('시점')
# 터미널로 출력 데이터 미리보기
print("----------------")
print(df)


# 시점 컬럼은 그대로 사용
years = df.index   
ages = df.columns 

plt.figure(figsize=(15,6))
bar_width = 0.13
x = np.arange(len(years)) 

# 막대 그래프 크기 및 위치 지정
plt.bar(range(len(years)), ages)
# for i, age in enumerate(ages):
#     plt.bar(x + i*bar_width, df[age], width=bar_width, label=age)

# 눈금 위치 지정 연령대별 막대 가운데로 지정
plt.xticks(x + bar_width*(len(ages)/2), years)

plt.title("연령대별 평균소득 변화") # title 이름
plt.xlabel("연도") # x축
plt.ylabel("평균소득(만원)") # y축
plt.legend() # 범례 출력
plt.show()
