/**
 * Event Application:
 * Handles event display and interactions on the Events page
 * 
*/

import {getEvents} from "../services/event_service.js";
import {getArtists} from "../services/artist_service.js";


/**
 * Formats an ISO data string for display
 * @param {string} date
 * @returns {string}
 * 
*/

function formatPerformanceDate(date){
    const [year, month, day] = date.split("-").map(Number);

    const performanceDate = new Date(year, month -1, day);

    return performanceDate.toLocaleDateString("en-US", {
        year:"numeric",
        month:"long",
        day:"numeric"
    });
}

/**
 * Resolves the artist image path
 * 
 * @param {string} imagePath
 * @returns {string}
 */

function resolveArtistImage(imagePath){
    if(
        imagePath.startsWith("http://") || 
        imagePath.startsWith("https://")||
        imagePath.startsWith("/")

    ){
        return imagePath;
    }

    if(imagePath.startsWith("../")){
        return imagePath;
    }

    return `../${imagePath}`;
}


/**
 * Creates an event card.
 * 
 * @param {Event} event
 * @param {Artist} artist
 * @returns {HTMLElement}
*/

function createEventCard(event, artist){
    const column = document.createElement("div");
    column.className = "col-12 col-md-6";

    const card = document.createElement("div");
    card.className = "card bg-dark text-light h-100";

    const image = document.createElement("img");
    image.src=resolveArtistImage(artist.image_url);
    image.alt=artist.name;
    image.className="card-img-top event_card_image";


    const cardBody = document.createElement("div");
    cardBody.className="card-body";

    const artistName = document.createElement("h3");
    artistName.className = "card-title";
    artistName.textContent=artist.name;


    const eventTitle=document.createElement("h5");
    eventTitle.className="card-text";
    eventTitle.textContent=event.event_title;

    const performanceDate = document.createElement("p");
    performanceDate.className="text-success fw-bold";


    performanceDate.textContent = 
        formatPerformanceDate(event.performance_date);

    // const eventStatus = document.createElement("p");
    // eventStatus.className = "text-secondary";
    // eventStatus.textContent = `Status: ${event.event_status}`;

    const eventStatus = document.createElement("p");
    const statusClasses = {

        Scheduled:"status-scheduled",
        Pending:"status-pending",
        Happening:"status-happening",
        Completed:"status-completed",
        Cancelled:"status-cancelled"

    };

    eventStatus.className=
        `event-status ${statusClasses[event.event_status]||""}`;
    eventStatus.textContent=event.event_status;

    const artistLink=document.createElement("a");
    artistLink.href=`artist_details.html?artist_id=${artist.artist_id}`;
    artistLink.className="btn btn-outline-info d-block mb-2";
    artistLink.textContent="Learn more about the artist ->";



    const ticketLink = document.createElement("a");
    ticketLink.href = "buytickets_price.html";
    ticketLink.className = "btn btn-primary d-block";
    ticketLink.textContent = "Buy Ticket";

    cardBody.append(
        artistName,
        eventTitle,
        performanceDate,
        eventStatus,
        artistLink,
        ticketLink
    );

    card.append(image, cardBody)
    column.append(card);

    return column;
}

/**
 * Retrieves events and artists, then displays the events
 * 
 * 
 * @returns {Promise<void>}
*/

async function displayEvents(){
    const eventContainer = document.getElementById("event-container");
    const eventMessage = document.getElementById("event-message");

    if(!eventContainer|| !eventMessage){
        console.error("Event page elements wer not found.")
        return;
    }

    eventMessage.textContent="Loading events...";

    console.log("DisplayEvents() started")

    try{
        //Retrieve events and artists simultaneously
        const [events, artists] = await Promise.all([
            getEvents(),
            getArtists()
        ]);

        //Create a lookup for artists using their IDs

        const artistMap=new Map(
            artists.map(artist=>[artist.artist_id,artist])
        );

        eventContainer.replaceChildren();


        //Display each event with its assocated artist

        events.forEach(event=>{
            const artist = artistMap.get(event.artist_id);

            if(!artist){
                console.warn(
                    `Artist not found for event:${event.event_id}`
                );
                return;
            }

            const eventCard=createEventCard(event,artist);
            eventContainer.appendChild(eventCard);
        });

        eventMessage.textContent=
            events.length === 0 ? "No events available." : "";
    }


    catch (error){

        console.error("Error displaying events:", error);
        eventMessage.textContent= "Unable to load events. Please try again later";

    }
}

//Load events when the page opens
displayEvents();



console.log("Event application loaded successfully")