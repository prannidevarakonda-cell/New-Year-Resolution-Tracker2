# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    unique_days = set()
    
    for checkin in checkins:
        if checkin[1] == resolution:
            unique_days.add(checkin[0])

    return len(unique_days)

# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    today_date = date.fromisoformat(today)
    dates = set()
    for checkin in checkins:
        checkin_date = date.fromisoformat(checkin[0])
        if checkin[1] == resolution and checkin_date <= today_date:
            dates.add(checkin_date)

    if not dates:
        return (0, 0)

    sorted_dates = sorted(dates)
    longest_streak = 0
    current_streak = 0
    previous_date = None

    for checkin_date in sorted_dates:
        if previous_date is not None and checkin_date == previous_date + timedelta(days=1):
            current_streak = current_streak + 1
        else:
            current_streak = 1

        longest_streak = max(longest_streak, current_streak)
        previous_date = checkin_date

    end_date = today_date

    if today_date not in dates:
        end_date = today_date - timedelta(days=1)

    current_streak = 0
    date_to_check = end_date
    while date_to_check in dates:
        current_streak += 1
        date_to_check = date_to_check - timedelta(days=1)

    return (longest_streak, current_streak)

# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    checked_days = set()
    today_date = date.fromisoformat(today)

    for checkin in checkins:
        checkin_date_text = checkin[0]
        checkin_resolution = checkin[1]

        if checkin_resolution == resolution:
            checkin_date = date.fromisoformat(checkin_date_text)

            if checkin_date <= today_date:
                checked_days.add(checkin_date)

    if not checked_days:
        return (0, 0)

    first_date = min(checked_days)
    months_with_freeze = set()
    current_streak = 0
    longest_streak = 0
    current_date = first_date

    while current_date <= today_date:
        if current_date in checked_days:
            current_streak += 1
            longest_streak = max(longest_streak, current_streak)

        elif current_date < today_date:
            month = (current_date.year, current_date.month)

            if month not in months_with_freeze:
                months_with_freeze.add(month)

            else:
                current_streak = 0

        current_date += timedelta(days=1)

    return (longest_streak, current_streak)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    return None


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None









#Print the results for a given resolution
if __name__ == "__main__":
    print("Welcome to the New Year's Resolution Tracker!")
    resolution = input("What resolution would you like to track? ").strip().lower()
    count = days_done(CHECKINS, resolution)
    print(f"Check-ins for {resolution}: {count}")
    longest_streak, current_streak = daily_streaks(CHECKINS, resolution, TODAY)
   
    freeze_longest_streak, freeze_current_streak = freeze_streaks(
        CHECKINS, resolution, TODAY
    )
    print(
        f"Longest streak with monthly freeze for {resolution}: "
        f"{freeze_longest_streak}; Current Streak: {freeze_current_streak}"
    )
