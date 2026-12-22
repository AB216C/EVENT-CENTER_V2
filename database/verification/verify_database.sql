SELECT * FROM Customer;
SELECT * FROM Booking;
SELECT * FROM Ticket;
SELECT * FROM Employee;
SELECT * FROM Department;
SELECT * FROM Inquiry_status;
select * FROM Seating_category;
SELECT * FROM artist;

SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
AND table_type = 'BASE TABLE'
ORDER BY table_name;


SELECT constraint_name, constraint_type
FROM information_schema.table_constraints
WHERE table_name = 'inquiry';