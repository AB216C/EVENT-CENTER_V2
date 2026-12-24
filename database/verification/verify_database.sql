SELECT * FROM Customer;
SELECT * FROM Booking;
SELECT * FROM Ticket;
SELECT * FROM Employee;
SELECT * FROM Department;
SELECT * FROM Inquiry_status;
select * FROM Seating_category;
SELECT * FROM Artist;
SELECT * FROM user_account;
SELECT * FROM Song;
SELECT * FROM Event;

SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
AND table_type = 'BASE TABLE'
ORDER BY table_name;


SELECT constraint_name, constraint_type
FROM information_schema.table_constraints
WHERE table_name = 'inquiry';

SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'user_account'
ORDER BY ordinal_position;

SELECT
    constraint_name,
    constraint_type
FROM information_schema.table_constraints
WHERE table_name = 'user_account';


SELECT
    employeeid,
    COUNT(*) AS total_accounts,
    STRING_AGG(username, ', ') AS usernames
FROM user_account
WHERE employeeid IS NOT NULL
GROUP BY employeeid
HAVING COUNT(*) > 1;


ALTER TABLE user_account
ADD CONSTRAINT uq_user_account_employee
UNIQUE (employeeid);

SELECT
    a.name,
    s.song_title,
    s.song_recognition
FROM Artist a
JOIN Song s ON a.ArtistID = s.ArtistID;