import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import font_manager, rc


#한글 깨짐 현상 해결 및 폰트지정
font_path = "C:\\Windows\\Fonts\\NanumGothic.TTF"
font = font_manager.FontProperties(fname=font_path).get_name()
rc('font', family=font)


#마이너스 부호 깨짐 현상 해결
import matplotlib

matplotlib.rcParams['axes.unicode_minus'] = False



#예산 csv 파일 읽어오기
data_budget= pd.read_csv('./budget.csv')

#x축에 들어갈 연도 리스트 생성
year = list(range(2013,2023,1))

#데이터 프레임 형식으로 변환
df = pd.DataFrame(data_budget)

    
a = str(input('그래프로 보고 싶은 항목을 입력해주세요: '))

#분야별 예산규모

예비비 = []
과학기술 = []
국토및지역개발= []
통신 = []
교통및물류 = []
산업_중소기업및에너지 = []
농림수산 = []
보건 = []
사회복지 = []
환경 = []
문화및관광 = []
교육 = []
국방 = []
외교_통일 = []
공공질서및안전 = []
일반행정 = []


#분야별로 나누어놓은 리스트에 2013~2022까지의 해당 분야 예산 값 담기
for i in range(0, 159, 16):
    예비비.append(df.iloc[i][5])
    과학기술.append(df.iloc[i+1][5])
    국토및지역개발.append(df.iloc[i+2][5])
    통신.append(df.iloc[i+3][5])
    교통및물류.append(df.iloc[i+4][5])
    산업_중소기업및에너지.append(df.iloc[i+5][5])
    농림수산.append(df.iloc[i+6][5])
    보건.append(df.iloc[i+7][5])
    사회복지.append(df.iloc[i+8][5])
    환경.append(df.iloc[i+9][5])
    문화및관광.append(df.iloc[i+10][5])
    교육.append(df.iloc[i+11][5])
    국방.append(df.iloc[i+12][5])
    외교_통일.append(df.iloc[i+13][5])
    공공질서및안전.append(df.iloc[i+14][5])
    일반행정.append(df.iloc[i+15][5])    
    


#분야별 리스트를 total리스트에 몰아넣기   (나중에 한번에 반복문 돌리기 위해)
total = [예비비, 과학기술, 국토및지역개발, 통신, 교통및물류, 산업_중소기업및에너지, 농림수산, 보건, 사회복지, 환경, 문화및관광, 교육, 국방, 외교_통일, 공공질서및안전, 일반행정]


#각 리스트에 문자열로 담긴 값들에서 쉼표뺴고 정수로 변환
for i in range(0, len(total), 1):
    for j in range (0, len(year), 1):
        temp = str(total[i][j])
        total[i][j] = temp.replace(',','')
    total[i] = [int(t) for t in total[i]]
    

#total 속 각 리스트의 모든 원소 단위변환  (억-->조)
for i in range(0, len(total), 1):
    for j in range(0, len(year), 1):
        total[i][j] = total[i][j]/10000
    
    


#분야 이름 문자열로 담은 리스트 생성(사용자가 입력한 값과 일치하는 리스트의 순서 찾기 위해)
list1 =  ['예비비', '과학기술', '국토및지역개발', '통신', '교통및물류', '산업_중소기업및에너지', '농림수산', '보건', '사회복지', '환경','문화및관광', '교육', '국방', '외교_통일', '공공질서및안전', '일반행정']

#순서 찾기
x = list1.index(a)

#사용자가 입력한 항목과 같은 분야의 리스트 추출
b = total[x]

#예산규모 쭉 프린트
print(a,'의 예산규모:',b)

title = '<연도별 ' + a + ' 분야' +' 예산 규모변화>'


plt.scatter(year,b, color = 'green', alpha= 1)
plt.plot(year, b, color = 'black', alpha = 1)
plt.title(title)
plt.xticks(year)
plt.tick_params(axis='x', direction='in', length=3, pad=6, labelsize=10, labelcolor='black', top=True)
plt.xlabel('연도(2013~2022)')
plt.ylabel('예산지출규모(단위: 조 원)')
plt.show()


#여기부터는 (예산-결산) 그래프 위한 과정

#결산 csv 파일 읽어오기
data_result = pd.read_csv('./result.csv')


df2 = pd.DataFrame(data_result)


#필요없는 열 지우기
df2 = df2.drop(['No.', '구분명', '분야코드'], axis = 1)


#분야별 결산 규모(계산 위해 임시로 생성)

예비비_a= []
과학기술_a = []
국토및지역개발_a= []
통신_a = []
교통및물류_a = []
산업_중소기업및에너지_a = []
농림수산_a = []
보건_a = []
사회복지_a = []
환경_a = []
문화및관광_a = []
교육_a = []
국방_a = []
외교_통일_a = []
공공질서및안전_a = []
일반행정_a = []


#결산 값 다 담기
for i in range(0, 111, 16):
    예비비_a.append(df2.iloc[i][2])
    과학기술_a.append(df2.iloc[i+1][2])
    국토및지역개발_a.append(df2.iloc[i+2][2])
    통신_a.append(df2.iloc[i+3][2])
    교통및물류_a.append(df2.iloc[i+4][2])
    산업_중소기업및에너지_a.append(df2.iloc[i+5][2])
    농림수산_a.append(df2.iloc[i+6][2])
    보건_a.append(df2.iloc[i+7][2])
    사회복지_a.append(df2.iloc[i+8][2])
    환경_a.append(df2.iloc[i+9][2])
    문화및관광_a.append(df2.iloc[i+10][2])
    교육_a.append(df2.iloc[i+11][2])
    국방_a.append(df2.iloc[i+12][2])
    외교_통일_a.append(df2.iloc[i+13][2])
    공공질서및안전_a.append(df2.iloc[i+14][2])
    일반행정_a.append(df2.iloc[i+15][2])   
    
 
#결산 값 리스트를 한 곳에 담은 total2 생성(한번에 형변환 위해)    
total2 = [예비비_a, 과학기술_a, 국토및지역개발_a, 통신_a, 교통및물류_a, 산업_중소기업및에너지_a, 농림수산_a, 보건_a, 사회복지_a, 환경_a, 문화및관광_a, 교육_a, 국방_a, 외교_통일_a, 공공질서및안전_a, 일반행정_a]

for i in range(0,len(total2), 1):
    total2[i] = [float(k) for k in total2[i]]


# (예산 - 결산) 값 리스트 (최종 출력)
예비비_b= []
과학기술_b = []
국토및지역개발_b= []
통신_b = []
교통및물류_b = []
산업_중소기업및에너지_b = []
농림수산_b = []
보건_b = []
사회복지_b = []
환경_b = []
문화및관광_b = []
교육_b = []
국방_b = []
외교_통일_b = []
공공질서및안전_b = []
일반행정_b = []

#예산 값 리스트 한번에 형변환(확실히 하기 위해)
for i in range(len(total)):
    total[i] = [float(k) for k in total[i]]

#(예산-결산) 값을 분야별로 _b 리스트에 담기(여기서 total은 예산 리스트가 담긴 리스트, total2는 결산 리스트가 담긴 리스트)
j =0
for i in range(0,7, 1):
    예비비_b.append(total[j][i+2]-total2[j][i])
    과학기술_b.append(total[j+1][i+2]-total2[j+1][i])
    국토및지역개발_b.append(total[j+2][i+2]-total2[j+2][i])
    통신_b.append(total[j+3][i+2]-total2[j+3][i])
    교통및물류_b.append(total[j+4][i+2]-total2[j+4][i])
    산업_중소기업및에너지_b.append(total[j+5][i+2]-total2[j+5][i])
    농림수산_b.append(total[j+6][i+2]-total2[j+6][i])
    보건_b.append(total[j+7][i+2]-total2[j+7][i])
    사회복지_b.append(total[j+8][i+2]-total2[j+8][i])
    환경_b.append(total[j+9][i+2]-total2[j+9][i])
    문화및관광_b.append(total[j+10][i+2]-total2[j+10][i])
    교육_b.append(total[j+11][i+2]-total2[j+11][i])
    국방_b.append(total[j+12][i+2]-total2[j+12][i])
    외교_통일_b.append(total[j+13][i+2]-total2[j+13][i])
    공공질서및안전_b.append(total[j+14][i+2]-total2[j+14][i])
    일반행정_b.append(total[j+15][i+2]-total2[j+15][i])
    
#결산 값을 제공하는 연도는 2015~2021년도뿐 이므로 해당 범위 리스트 생성(x축에 들어갈)
year2 = list(range(2015, 2022, 1))


#예산 그래프 그릴 때처럼 사용자가 입력한 분야와 같은거 매칭하기 위해 (예산-결산) 리스트를 다 total3에 몰아넣고 같은 과정

total3 = [예비비_b, 과학기술_b, 국토및지역개발_b, 통신_b, 교통및물류_b, 산업_중소기업및에너지_b, 농림수산_b, 보건_b, 사회복지_b, 환경_b, 문화및관광_b, 교육_b, 국방_b, 외교_통일_b, 공공질서및안전_b, 일반행정_b]

list2 =  ['예비비', '과학기술', '국토및지역개발', '통신', '교통및물류', '산업_중소기업및에너지', '농림수산', '보건', '사회복지', '환경','문화및관광', '교육', '국방', '외교_통일', '공공질서및안전', '일반행정']
y = list2.index(a)

c = total3[y]

print(a,'의 (예산-결산)값:',c)


#(예산-결산) 그래프 
plt.scatter(year2,c, color = 'green', alpha= 1)
plt.plot(year2, c, color = 'black', alpha = 1)
plt.title('연도별 해당 분야의 "예산-결산" 수치 그래프')
plt.xticks(year2)
plt.tick_params(axis='x', direction='in', length=3, pad=6, labelsize=10, labelcolor='black', top=True)
plt.xlabel('연도(2015~2021)')
plt.ylabel('예산지출규모(단위: 조 원)')
plt.show()


