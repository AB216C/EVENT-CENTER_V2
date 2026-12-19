
-- Artist SEED DATA

INSERT INTO Artist(name, phone, email, address, summary_bio ) 
VALUES
('Burna Boy', '250-444-4443','burnab@gmail.com','Nigeria', '2023 BET Awards'),
('Don William', '250-343-4543' , 'donw@gmail.com' , 'Ohio' , 'Internationally-Recognized'),
('Kendrick Lamar' , '250-222-3333', 'kendl@gmail.com', 'California' , 'Best Rap Album'),
( 'Juan Guerra' , '250-400-5003' , 'juang@gmail.com' , 'Mexico' , 'Best-selling Latin music Artist');

-- Customer SEED DATA

INSERT INTO Customer(name, phone, email, address)
VALUES
( 'James Saka' , '400-300-3330', 'jamess@gmail.com' , 'Ghana'),
( 'Messi Zack', '200-333-2100', 'messiz@gmail.com' , 'Portugal'),
( 'Peter Kagabo','250-205-3030', 'peterk@gmail.com' , 'Tanzania');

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

-- INQUIRY SEED DATA

INSERT INTO Inquiry(CustomerID, Inquiry_message, inquiry_status)
VALUES 
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'), 'Awesome event', 'Pending'),
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'), 'Best performance', 'Under_Review'),
((SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'), 'Refund Request', 'Responded'),
((SELECT CustomerID FROM Customer WHERE email = 'peterk@gmail.com'), 'Book an Appointment', 'Awaiting_Customer'),
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'), 'Refund Request', 'Resolved'),
((SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'), 'Book an appointment', 'Closed')


RETURNING InquiryID, CustomerID, Inquiry_message, inquiry_status, created_at;


-- User_Account SEED DATA

INSERT INTO User_Account(CustomerID, username, password_hash, account_status)
VALUES
((SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'),'James','hash_1', 'New'),
((SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'), 'MessiZ','hash_2', 'Active'),
((SELECT CustomerID FROM Customer WHERE email = 'peterk@gmail.com'), 'PeterK', 'hash_3', 'Closed')

RETURNING AccountID, CustomerID, username, password_hash, account_status, created_at;

-- Ticket SEED DATA

INSERT INTO Ticket(LocationID, categoryID, capacity, ticket_sold)

VALUES

((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),30, 20),
((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),30, 20),
((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Middle'),30, 20),
((SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'),30, 20),


((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),40, 25),

((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),40, 25),

((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Middle'),40, 25),

((SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'),40, 30),


((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),50, 40),

((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),50, 30),

((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Middle'),50, 40),
((SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'),50, 30);


-- Booking SEED DATA

INSERT INTO Booking(ArtistID, CustomerID, LocationID, CategoryID,
performance_date, ticket_quantity,booking_price)

VALUES

((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'), 
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),
'2027-01-30', 3, 600),

((SELECT ArtistID FROM Artist WHERE email='donw@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),
'2027-07-11', 1, 170),

((SELECT ArtistID FROM Artist WHERE email='kendl@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'peterk@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'Patriot-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),
'2027-08-17',1,150),

((SELECT ArtistID FROM Artist WHERE email='kendl@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'jamess@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'VIP'),
'2027-08-11',5, 350),

((SELECT ArtistID FROM Artist WHERE email='donw@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'messiz@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'Memorial-Stadium'),
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Front'),
'2027-05-15', 1, 100),

((SELECT ArtistID FROM Artist WHERE email='burnab@gmail.com'),
(SELECT CustomerID FROM Customer WHERE email = 'peterk@gmail.com'),
(SELECT LocationID FROM Location WHERE name = 'ATT-Stadium'), 
(SELECT CategoryID FROM Seating_Category WHERE category_name = 'Back'),
'2027-07-01', 2, 100)

RETURNING BookingID, ArtistID, CustomerID, LocationID, CategoryID, 
        performance_date, ticket_quantity, booking_price, booking_date;

