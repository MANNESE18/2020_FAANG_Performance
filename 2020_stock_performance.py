


# brings in neccesary libraries/tools
import sqlite3
import csv
from datetime import datetime
from collections import defaultdict

conn = sqlite3.connect('2020_comparison.sqlite')
cur = conn.cursor()

# clears SQL and creates desired table for each security
cur.executescript('''
DROP TABLE IF EXISTS sp500_returns;
DROP TABLE IF EXISTS facebook_returns;
DROP TABLE IF EXISTS amazon_returns;
DROP TABLE IF EXISTS apple_returns;
DROP TABLE IF EXISTS netflix_returns;
DROP TABLE IF EXISTS google_returns;

CREATE TABLE sp500_returns(
week INTEGER,
change REAL
);

CREATE TABLE facebook_returns(
week INTEGER,
change REAL
);

CREATE TABLE amazon_returns(
week INTEGER,
change REAL
);

CREATE TABLE apple_returns(
week INTEGER,
change REAL
);

CREATE TABLE netflix_returns(
week INTEGER,
change REAL
);


CREATE TABLE google_returns(
week INTEGER,
change REAL
);
''')
# desired year I want to filter for
# sets data to start at "1" not "0"
target_year = 2020
week_num = 1

# commands to sort, work with and pull correct data
weekly_sp500 = defaultdict(list)
f_sp500 = input("Enter sp500 file:")

# sets up file to be read based on lables of columns -> protects against spaces or commas in data (not by items in a list)
with open (f_sp500, 'r') as a:
    reader = csv.DictReader(a)
    # puts date from file in right format to be looked at
    # filters for right data -> first half of 2020
    for row in reader:
        date_obj = datetime.strptime(row['Date'], "%Y-%m-%d")
        if date_obj.year != target_year or date_obj.month > 6:
            continue
        # finds the week # from the date
        # pulls data from column to find close prices (labeled "S&P500" in this file)
        # sends data to empty list
        week_n = date_obj.strftime("%W")
        adj_close = float(row['S&P500'])
        weekly_sp500[week_n].append(adj_close)
# finds previous friday close of security to calculate weekly return more accurately
# instead of monday (open) -> friday (close)
# protection if there is no previous friday (ex. 1st week of year)
sp500_previous_friday_close = None
for week,price in weekly_sp500.items():
    if sp500_previous_friday_close is not None:
        pct_change = (price[-1] - sp500_previous_friday_close) / sp500_previous_friday_close
    else:
        pct_change = (price[-1] - price[0]) / price[0]
    display_week = int(week) + 1
    sp500_previous_friday_close = price[-1]
    # sends desired columns + data to the table
    cur.execute("INSERT INTO sp500_returns (week, change) VALUES (?,?)", (display_week, pct_change))

# same steps as sp500 table
weekly_facebook = defaultdict(list)
f_facebook = input("Enter facebook file:")
with open (f_facebook, 'r') as b:
    reader = csv.DictReader(b)
    for row in reader:
        date_obj = datetime.strptime(row['Date'], "%Y-%m-%d")
        if date_obj.year != target_year or date_obj.month > 6:
            continue
        week_n = date_obj.strftime("%W")
        # finds column labeled "Adj Close" to locate price data
        adj_close = float(row['Adj Close'])
        weekly_facebook[week_n].append(adj_close)
facebook_previous_friday_close = None
for week,price in weekly_facebook.items():
    if facebook_previous_friday_close is not None:
        pct_change = (price[-1] - facebook_previous_friday_close) / facebook_previous_friday_close
    else:
        pct_change = (price[-1] - price[0]) / price[0]
    display_week = int(week) + 1
    facebook_previous_friday_close = price[-1]   
    cur.execute("INSERT INTO facebook_returns (week, change) VALUES (?,?)", (display_week, pct_change))

# same steps as sp500 table
weekly_amazon = defaultdict(list)
f_amazon = input("Enter amazon file:")
with open (f_amazon, 'r') as c:
    reader = csv.DictReader(c)
    for row in reader:
        date_obj = datetime.strptime(row['Date'], "%Y-%m-%d")
        if date_obj.year != target_year or date_obj.month > 6:
            continue
        week_n = date_obj.strftime("%W")
        # finds column labeled "Adj Close" to locate price data
        adj_close = float(row['Adj Close'])
        weekly_amazon[week_n].append(adj_close)
amazon_previous_friday_close = None
for week,price in weekly_amazon.items():
    if amazon_previous_friday_close is not None:
        pct_change = (price[-1] - amazon_previous_friday_close) / amazon_previous_friday_close
    else:
        pct_change = (price[-1] - price[0]) / price[0]
    display_week = int(week) + 1
    amazon_previous_friday_close = price[-1] 
    cur.execute("INSERT INTO amazon_returns (week, change) VALUES (?,?)", (display_week, pct_change))

# same steps as sp500 table
weekly_apple = defaultdict(list)
f_apple = input("Enter apple file:")
with open (f_apple, 'r') as d:
    reader = csv.DictReader(d)
    for row in reader:
        date_obj = datetime.strptime(row['Date'], "%Y-%m-%d")
        if date_obj.year != target_year or date_obj.month > 6:
            continue
        week_n = date_obj.strftime("%W")
        # finds column labeled "Adj Close" to locate price data
        adj_close = float(row['Adj Close'])
        weekly_apple[week_n].append(adj_close)
apple_previous_friday_close = None
for week,price in weekly_apple.items():
    if apple_previous_friday_close is not None:
        pct_change = (price[-1] - apple_previous_friday_close) / apple_previous_friday_close
    else:
        pct_change = (price[-1] - price[0]) / price[0]
    apple_previous_friday_close = price[-1]
    display_week = int(week) + 1
    cur.execute("INSERT INTO apple_returns (week, change) VALUES (?,?)", (display_week, pct_change))

# same steps as sp500 table
weekly_netflix = defaultdict(list)        
f_netflix = input("Enter netflix file:")
with open (f_netflix, 'r') as e:
    reader = csv.DictReader(e)
    for row in reader:
        date_obj = datetime.strptime(row['Date'], "%Y-%m-%d")
        if date_obj.year != target_year or date_obj.month > 6:
            continue
        week_n = date_obj.strftime("%W")
        # finds column labeled "Adj Close" to locate price data
        adj_close = float(row['Adj Close'])
        weekly_netflix[week_n].append(adj_close)
netflix_previous_friday_close = None
for week,price in weekly_netflix.items():
    if netflix_previous_friday_close is not None:
        pct_change = (price[-1] - netflix_previous_friday_close) / netflix_previous_friday_close
    else:
        pct_change = (price[-1] - price[0]) / price[0]
    display_week = int(week) + 1
    netflix_previous_friday_close = price[-1] 
    cur.execute("INSERT INTO netflix_returns (week, change) VALUES (?,?)", (display_week, pct_change))

# same steps as sp500 table
weekly_google = defaultdict(list)        
f_google = input("Enter google file:")
with open (f_google, 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        date_obj = datetime.strptime(row['Date'], "%Y-%m-%d")
        if date_obj.year != target_year or date_obj.month > 6:
            continue
        week_n = date_obj.strftime("%W")
        # finds column labeled "Adj Close" to locate price data
        adj_close = float(row['Adj Close'])
        weekly_google[week_n].append(adj_close)
google_previous_friday_close = None
for week,price in weekly_google.items():
    if google_previous_friday_close is not None:
        pct_change = (price[-1] - google_previous_friday_close) / google_previous_friday_close
    else:
        pct_change = (price[-1] - price[0]) / price[0]
    display_week = int(week) + 1
    google_previous_friday_close = price[-1] 
    cur.execute("INSERT INTO google_returns (week, change) VALUES (?,?)", (display_week, pct_change))

# brings in data from all relevant tables
# takes desried data from each table to be put in one overall table
all_tables = ["sp500_returns", "facebook_returns", "amazon_returns", "apple_returns", "netflix_returns", "google_returns"]
joined_data = {}
for i, table_name in enumerate(all_tables):
    cur.execute(f"SELECT week, change FROM {table_name}")
    rows = cur.fetchall()
    for week,val in rows:
        if week not in joined_data:
            joined_data[week] = [None] * 6
        joined_data[week][i] = val
final_table = []
for week in sorted(joined_data.keys()):
    row = [week] + joined_data[week]
    final_table.append(row)

# sets up formatting for how data should look in python once printed (spacing, decimals, format)
print(f"{'week_number':<20} | {'sp500':<20} | {'facebook':<20} | {'amazon':<20} | {'apple':<20} | {'netflix':<20} | {'google':<20}")
print("-"*150)
for entry in final_table:
    week, sp500, facebook, amazon, apple, netflix, google = entry
    # protection in case certain data is not present
    def f(val):
        if val is None:
            return f"{'N/A': <20}"
        return f"{val:<20.2%}"
    print(f"{week:<20} | {f(sp500)} | {f(facebook)} | {f(amazon)} | {f(apple)} | {f(netflix)} | {f(google)}")

conn.commit()
conn.close()
