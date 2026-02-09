import re

time = '1h 45m,360s,25m,30m 120s,2h 60s'
time_1 = re.split(r'[,\s]+', time)

seconds = []
minutes = []
hours = []
sum = 0

for i in time_1:

    if 's' in i:
        num_str = i.replace('s', '')
        num = int(num_str)
        seconds.append(num)
        sum += num / 60
    
    elif 'm' in i:
        num_str = i.replace('m', '')
        num = int(num_str)
        minutes.append(num)
        sum += num  

    elif 'h' in i:
        num_str = i.replace('h', '')
        num = int(num_str)
        hours.append(num)
        sum += num * 60  

print("Итого в минутах:", sum)