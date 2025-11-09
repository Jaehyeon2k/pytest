import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.family'] = 'Gulim' 
df = pd.read_csv('연령대별_소득2.csv', encoding='utf8', index_col=0, header=1)
print("-------------------------")
print(df)


years = df.columns
x = np.arange(len(years))
bar_width = 0.13

# 그래프 기본 설정
plt.figure(figsize=(15, 6))

# 연령대별 막대 그래프 위치, 크기 지정
for i, age in enumerate(df.index):
    plt.bar(x + i*bar_width, df.loc[age], width=bar_width, label=age)

# 눈금 위치 지정
plt.xticks(x + bar_width*(len(df.index)/2.5), years)

# 제목, 축 레이블, 범례
plt.title("연령대별 평균소득 변화")
plt.xlabel("연도")
plt.ylabel("평균소득(만원)")
plt.legend(title="연령대")
plt.show()