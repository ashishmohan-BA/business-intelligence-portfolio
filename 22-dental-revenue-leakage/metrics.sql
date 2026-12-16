-- Each attendance fact: one published row; 'distinct rows' is sensitivity only.
CREATE VIEW schedule_cells AS
WITH populations AS (
  SELECT 'published' AS basis, month, weekday, hour, minutes, no_show
  FROM appointments
  UNION ALL
  SELECT 'distinct source rows', month, weekday, hour, minutes, no_show
  FROM appointments WHERE first_exact = 1
)
SELECT basis, month, weekday, hour, COUNT(*) AS bookings,
       SUM(no_show) AS no_shows, SUM(minutes) AS booked_minutes,
       SUM(minutes * no_show) AS no_show_minutes
FROM populations GROUP BY basis, month, weekday, hour;
