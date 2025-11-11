import datetime

now = datetime.datetime.now()
print(now) #kuvab süsteemi praeguse kuupäeva ja täpse kellaaja
print(now.year) #kuvab praeguse aasta
print(now.month) #kuvab paeguse kuu (1-12)
print(now.day) #kuvab praeguse kuupäeva numbri (1-31)
print(now.hour) #kuvab praeguse tunni (0-23)

weekday = now.strftime("%A")
print(weekday)