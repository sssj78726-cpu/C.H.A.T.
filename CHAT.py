import sqlite3
import datetime ; import requests; from bs4 import BeautifulSoup

conn = sqlite3.connect('dat.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS dat
(id INTEGER PRIMARY KEY,name TEXT )''')
now = datetime.datetime.now()
hist = []
print('hello user')
chs = input('you new? ')
if chs == 'yes':
   name = input('your name: ')
   cursor.execute(f"INSERT INTO dat (name) VALUES ('{name}')")
   conn.commit()
   print(f'hello {name}')
   hist.append('make account')
   current_user = name
elif chs == 'no':
    name = input('name: ')
    cursor.execute("SELECT * FROM dat WHERE name = ?",(name,))
    user = cursor.fetchone()
    if user:
        print('welkome back,',name)
        current_user = name
    else:
        print('name not found')
        current_user = None
else:
    print('unkown user')
    current_user = None
   

while True:
    if not current_user:
        print('restart and reg')
        break
    msge = input('print question ')
    if msge == 'date':        
        print('now date:',now.year,'.',now.month,'.',now.day)
        hist.append('date')
    elif msge == 'time':
        print(f'{name},now time is {now.hour}.{now.minute}.{now.second}')
        hist.append('time')
    elif msge == 'mood':
       hist.append('mood')
       mood = input('all good. how are you? ')
       if mood == 'good' or mood == 'so good':
           print('its super')
       elif mood == ' bad':
           print('is bad time,but dont cry and relax')
       else:
           print('i glad for you')
    elif msge =='history':
        print('history:',hist)
        hist.append('show history')
    elif msge == 'exit':
        hist.append('exit')
        print('poka')
        break
    elif msge == 'pogoda':
        city = input('your city: ')
        if city.lower() == 'SPB' or city.lower() == 'piterburg':
            url = 'https://www.gismeteo.ru/weather-st-petersburg-4079/'
            response = requests.get(url)
            soup = BeautifulSoup(response.text,'html.parser')

            temp_tag = soup.find('span',{'class' : 'unit unit_temperature_c'})
            if temp_tag:
                 temp = temp_tag.text.strip()
                 print('in spb now:',temp,'C')
            else:
                print('error 02')

conn.close
