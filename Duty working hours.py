import httpx
import jdatetime
import json
from pprint import pprint

URL_API= "https://pnldev.com/api/calender"

def get_date():
    date_now = jdatetime.datetime.now().year
    # date_now = 1403
    params = {
        "year": date_now,
        "holiday": True
    }
    request = httpx.get(URL_API, params=params, timeout=10)
    if request.status_code == 200:
        return request.json()
    return print(request.status_code)


def save_data():
    date = get_date()
    if not date:
        return print("not data")
    fil_date = date['result']
    valid_date = {}
    for mon, days in fil_date.items():
        valid_date[mon] = {}
        for day, info in days.items():
            solar = info.get('solar')
            solar_date = f"{solar.get('year')}-{solar.get('month'):02}-{solar.get('day'):02}"
            valid_date[mon][day] = {
                'solar': solar_date,
                'event': info['event'],
                'dayWeek': solar['dayWeek']
                
            }
    with open('days.json', 'w', encoding='UTF-8') as f:
        json.dump(valid_date, f, indent=4, ensure_ascii=False)
        print('done')

def monthly_work_hours():
    save_data()
    work_hours = 7.33
    # yaer = jdatetime.datetime(1403, 1, 1)
    yaer = jdatetime.datetime.now()
    with open('days.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
        new_data = []
        for month, info in data.items():
            mo = int(month) - 1
            total_day = jdatetime.j_days_in_month[mo]
            if jdatetime.datetime.isleap(yaer) and mo == 11:
                total_day = 30
            x = len(info)
            new_data.append({
                 "month": month,
                 'holydate': x,
                 'days': total_day
            })
        date_worder = []
        for i in new_data:
            months = i['month']
            holydate = i['holydate']
            total_days = i['days']
            days = total_days - holydate
            hours = days * work_hours
            date_worder.append({
                "year": str(yaer.year),
                "month": months,
                "dayworker" : days,
                "holydate": holydate,
                "total_days": total_days,
                "hours" : f"{hours:.2f}",
            })
        with open('worker.json', 'w') as f:
            json.dump(date_worder, f, indent=4, ensure_ascii=False)
            
        print("Done")
            
       
        
monthly_work_hours()