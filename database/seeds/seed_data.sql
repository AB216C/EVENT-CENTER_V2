
-- Artist SEED DATA

INSERT INTO Artist(name, phone, email, address, summary_bio, image_url ) 
VALUES
('Burna Boy', '250-444-4443','burnab@gmail.com','Nigeria', '2023 BET Awards', 'assets/Burna-Boy.webp'),
('Don William', '250-343-4543' , 'donw@gmail.com' , 'Ohio' , 'Internationally-Recognized','assets/donwilliam_pic.jpg'),
('Kendrick Lamar' , '250-222-3333', 'kendl@gmail.com', 'California' , 'Best Rap Album','assets/Kendrick Lamar.avif'),
('Juan Guerra', '250-400-5003' , 'juang@gmail.com' , 'Mexico' , 'Best-selling Latin music Artist', 'assets/Juan_Luis.jpg');

-- Song Seed Data

INSERT INTO Song(ArtistID, song_title, song_recognition)
VALUES 
((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'), 'City Boys', 'Popular'),
((SELECT ArtistID FROM Artist WHERE email='donw@gmail.com'), 'I Believe in You', 'Award-Nominated'),
((SELECT ArtistID FROM Artist WHERE email='kendl@gmail.com'), 'Humble', 'Award-Winning'),
((SELECT ArtistID FROM Artist WHERE email='juang@gmail.com'), 'Bachata', 'Best Music Video'),
((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'), 'On The Low', 'Not recognized yet');

-- EVENT SEED DATA

INSERT INTO Event(ArtistID, event_title, performance_date, event_status)
VALUES
((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'),'Christmass Eve', '2027-06-01', 'Scheduled'),
((SELECT ArtistID FROM Artist WHERE email='donw@gmail.com'),'Friday Party', '2027-07-11','Completed'),
((SELECT ArtistID FROM Artist WHERE email='kendl@gmail.com'),'Hangout Party', '2027-08-17','Pending'),
((SELECT ArtistID FROM Artist WHERE email='juang@gmail.com'),'NewYear Groove', '2027-04-11','Happening'),
((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'),'Saturday Show', '2027-06-30','Scheduled'),
((SELECT ArtistID FROM Artist WHERE email='donw@gmail.com'),'Friday Party', '2027-07-20','Cancelled');

-- Customer SEED DATA

INSERT INTO Customer(name, phone, email, address)
VALUES
( 'James Saka' , '400-300-3330', 'jamess@gmail.com' , 'Ghana'),
( 'Messi Zack', '200-333-2100', 'messiz@gmail.com' , 'Portugal'),
( 'Peter Cool','250-205-3030', 'peterc@gmail.com' , 'Tanzania');

--  Location SEED DATA

INSERT INTO Location(name, address)
VALUES
( 'ATT-Stadium' , 'Texas'),
( 'Memorial-Stadium' , 'Nebraska'),
( 'Patriot-Stadium' , 'Kansas');

-- SEATING CATEGORY SEED DATA

INSERT INTO Seating_Category(category_name)
VALUES 
( 'VIP'),
( 'Front'),
( 'Middle'),
( 'Back');

-- INQUIRY_STATUS SEED DATA
INSERT INTO Inquiry_status(status_name)
VALUES
('PENDING'),
('UNDER_REVIEW'),
('RESPONDED'),
('AWAITING_CUSTOMER'),
('RESOLVED'),
('CLOSED');

-- INQUIRY SEED DATA

INSERT INTO Inquiry(CustomerID, StatusID, Inquiry_message)
VALUES 
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'), (SELECT StatusID FROM Inquiry_status WHERE status_name='PENDING'),'Awesome event'),
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'), (SELECT StatusID FROM Inquiry_status WHERE status_name='UNDER_REVIEW'),'Best performance'),
((SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'), (SELECT StatusID FROM Inquiry_status WHERE status_name='RESPONDED'),'Refund Request'),
((SELECT CustomerID FROM Customer WHERE email = 'peterc@gmail.com'), (SELECT StatusID FROM Inquiry_status WHERE status_name='AWAITING_CUSTOMER'),'Book an Appointment'),
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'), (SELECT StatusID FROM Inquiry_status WHERE status_name='RESOLVED'),'Refund Request'),
((SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'), (SELECT StatusID FROM Inquiry_status WHERE status_name='CLOSED'),'Book an appointment')


RETURNING InquiryID, CustomerID, StatusID, Inquiry_message, created_at;

-- Department SEED DATA
INSERT INTO Department(department_name)
VALUES
('Event Management'),
('Artist Management'),
('Inquiry Management'),
('Customer Management'),
('Booking Management'),
('Ticket Management'),
('Venue Management'),
('System Administration');

-- Employee SEED DATA
INSERT INTO Employee(DepartmentID, name, phone, email, address)
VALUES
((SELECT DepartmentID from Department WHERE department_name = 'Event Management'), 'Karibu Simba', '400-300-3404','karibus@gmail.com', 'Canada'),
((SELECT DepartmentID from Department WHERE department_name = 'Artist Management'), 'Godson Habari', '200-333-9393','gods@gmail.com', 'USA'),
((SELECT DepartmentID from Department WHERE department_name  = 'Inquiry Management'), 'Kagabo Nzenze', '400-300-3456','kagabonz@gmail.com', 'RWANDA'),
((SELECT DepartmentID from Department WHERE department_name  = 'Customer Management'), 'Kamanzi Jude', '400-300-3404','kamanzij@gmail.com', 'Burundi'),
((SELECT DepartmentID from Department WHERE department_name  = 'Event Management'), 'Zigzag Peter', '400-300-3000','zigzagp@gmail.com', 'Tanzania');

-- User_Account SEED DATA

INSERT INTO User_Account(CustomerID, EmployeeID, username, password_hash, account_status)
VALUES
(NULL, (SELECT EmployeeID FROM Employee WHERE email='karibus@gmail.com' ), 'Karibu s','hash_1', 'New'),
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'), NULL, 'James K','hash_2', 'Active'),
(NULL,(SELECT EmployeeID FROM Employee WHERE email='gods@gmail.com'), 'Godson H','hash_3', 'New'),
(NULL,(SELECT EmployeeID FROM Employee WHERE email='kagabonz@gmail.com'), 'Kagabo Nze','hash_5', 'New'),
(NULL,(SELECT EmployeeID FROM Employee WHERE email='kamanzij@gmail.com'), 'Kamanzi Ju','hash_6', 'New'),
((SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'),NULL, 'Messi Z','hash_7', 'Active'),
((SELECT CustomerID FROM Customer WHERE email = 'peterc@gmail.com'),NULL, 'Peter C', 'hash_8', 'Closed')

RETURNING AccountID, CustomerID,EmployeeID, username, password_hash, account_status, created_at;

-- Ticket SEED DATA

INSERT INTO Ticket(LocationID, CategoryID, capacity)
VALUES
((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),30),
((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),30),
((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Middle'),30),
((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'),30),

((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),40),
((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),40),
((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Middle'),40),
((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'),40),


((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),50),
((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),50),
((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Middle'),50),
((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'),50)

RETURNING LocationID, CategoryID, capacity, ticket_sold;


-- Booking SEED DATA

INSERT INTO Booking(ArtistID, CustomerID, LocationID, CategoryID,
ticket_quantity,booking_price)

VALUES
((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'), 
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),3, 600),

((SELECT ArtistID FROM Artist WHERE email='donw@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),1, 170),

((SELECT ArtistID FROM Artist WHERE email='kendl@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'peterc@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),1,150),

((SELECT ArtistID FROM Artist WHERE email='kendl@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),5, 350),

((SELECT ArtistID FROM Artist WHERE email='donw@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),1, 100),

((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'peterc@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'), 
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'), 2, 100)

RETURNING BookingID, ArtistID, CustomerID, LocationID, CategoryID,
        ticket_quantity, booking_price, booking_date;

