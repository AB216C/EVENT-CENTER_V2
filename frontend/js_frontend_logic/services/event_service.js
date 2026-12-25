/*
Event Service:
Handles communication between frontend and the backend
event API using HTTP requests.
*/

// import {Event} from '../types/event';

/** @typedef {import('../types/event.js').Event} Event*/
//Backend event API Configuration
//Define the base URL used for all event-related API requests

const API_URL = 'http://127.0.0.1:5000/api/events/';

//Retrieves all event from the backend.

/** @returns {Promise<Event[]>} */
export async function getEvents(){
    const response = await fetch(API_URL)

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to fetch events')
        }
    else
        return response.json();
}

//Create a New event
//Send a POST request containing the new event's information
/**
 * @param {Omit<Event,'event_id'>} event
 * @returns {Promise<Event>} 
 */
export async function createEvent(event){
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-type':'application/json',
        },
        body: JSON.stringify(event)
    });

        //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to create event')
        }
    else
        return response.json();

}


//Update an existing event
//SEND PATCH request containing the event ID and updated information
//Partial updates allow the request to include only the supplied fields
/**
 * @param {string} eventID
 * @param {Partial<Omit<Event, 'event_id'>>}
 * @return {Promise<Event>}
*/
export async function updateEvent(eventID,event){
    const response = await fetch(`${API_URL}${eventID}`,{
        method: 'PATCH',
        headers: {
            'Content-type': 'application/json',
        },
        body:JSON.stringify(event)
    })

            //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to update event')
        }
    else
        return response.json();
}


//Delete an existing event from the backend
//Send a delete request using the event's unique ID
/**
 * @param {string} eventID
 * @return {Promise<void>}
*/
export async function deleteEvent(eventID){
    const response = await fetch(`${API_URL}${eventID}`,{
        method:'DELETE',
    
    });

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to delete event')
        }
}