CREATE TABLE Artist(
    ArtistID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(100),
    email VARCHAR(100) NOT NULL UNIQUE,
    address VARCHAR(150),
    summary_bio  VARCHAR(250)

);

CREATE TABLE Customer(
    CustomerID UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(100),
    email VARCHAR(100) NOT NULL UNIQUE,
    address VARCHAAR(150)
    

);