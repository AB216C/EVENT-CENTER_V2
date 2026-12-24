CREATE TABLE Artist(
    ArtistID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(25),
    email VARCHAR(250) NOT NULL UNIQUE,
    address VARCHAR(150),
    summary_bio  TEXT,
    image_url VARCHAR(500)
);

CREATE TABLE Song(
    SongID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ArtistID UUID NOT NULL REFERENCES Artist(ArtistID),
    song_title VARCHAR(100) NOT NULL,
    song_recognition VARCHAR(100) NOT NULL 

);

CREATE TABLE Event(
    EventID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ArtistID UUID NOT NULL REFERENCES Artist(ArtistID),
    event_title VARCHAR(100) NOT NULL, 
    performance_date DATE NOT NULL,
    event_status VARCHAR(100) NOT NULL DEFAULT 'Scheduled',

    CHECK (event_status IN(
        'Pending',
        'Scheduled',
        'Happening',
        'Completed',
        'Cancelled'
    ))
);


CREATE TABLE Customer(
    CustomerID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(25),
    email VARCHAR(100) NOT NULL UNIQUE,
    address VARCHAR(150)
);

CREATE TABLE Location(
    LocationID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL UNIQUE,
    address VARCHAR(150) NOT NULL
);

CREATE TABLE Seating_Category(
    CategoryID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    category_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Department(
    DepartmentID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    department_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Employee(
    EmployeeID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    DepartmentID UUID NOT NULL REFERENCES Department(DepartmentID),
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(25),
    email VARCHAR(100) NOT NULL UNIQUE,
    address VARCHAR(150)
);

CREATE TABLE Inquiry_status(
    StatusID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    status_name VARCHAR(100) NOT NULL UNIQUE
);


CREATE TABLE Inquiry(
    InquiryID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    CustomerID UUID NOT NULL REFERENCES Customer(CustomerID),
    StatusId UUID NOT NULL REFERENCES Inquiry_status(StatusID),
    inquiry_message TEXT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE User_Account(
    AccountID UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    CustomerID UUID UNIQUE REFERENCES Customer(CustomerID),
    EmployeeID UUID UNIQUE REFERENCES Employee(EmployeeID),

    username VARCHAR(50) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    account_status VARCHAR(50) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CHECK((CustomerID IS NULL AND EmployeeID IS NOT NULL) OR (CustomerID IS NOT NULL and EmployeeID IS NULL))
);


CREATE TABLE Ticket(
    LocationID UUID NOT NULL REFERENCES Location(LocationID),
    CategoryID UUID NOT NULL REFERENCES Seating_Category(CategoryID),
    capacity INTEGER NOT NULL CHECK(capacity>0),
    ticket_sold INTEGER NOT NULL DEFAULT 0 CHECK(ticket_sold>=0 AND ticket_sold<=capacity),

    PRIMARY KEY(LocationID, CategoryID)

);

CREATE TABLE Booking(
    BookingID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    ArtistID UUID NOT NULL REFERENCES Artist(ArtistID),
    CustomerID UUID NOT NULL REFERENCES Customer(CustomerID),
    LocationID UUID NOT NULL,
    CategoryID UUID NOT NULL,
    ticket_quantity INTEGER NOT NULL CHECK(ticket_quantity>0),
    booking_price DECIMAL(10,2) NOT NULL CHECK(booking_price>=0),
    booking_date TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY(LocationID, CategoryID) REFERENCES Ticket(LocationID,CategoryID)
);



