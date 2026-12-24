/*
Artist Service:
Handles communication between frontend and the backend

Artist API using HTTP requests.

*/

import {Artist} from '../types/artist';

/** @typedef {import('..types/artist.js').Artist} Artist*/


//Backend artist API Configuration
//Define the base URL used for all artist-related API requests


const API_URL = 'http://127.0.0.1:5000/api/artists'


//Retrieves all Artist from the backend.

/** @returns {Promise<Artist[]>} */
export async function getArtist(){
    const response = await fetctch(API_URL)

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to fetch artists')
        }
    else
        return response.json();
}


//Create a New Artist
//Send a POST request containing the new artist's information

/**
 * @param {Omit<Artist,'artist_id'>} artist
 * @returns {Promise<Artist>} 
 */
export async function createArtist(artist){
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-type':'application/json',
        },
        body: JSON.stringify(artist)
    });

        //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to create artist')
        }
    else
        return response.json();

}


//Update an existing artist
//SEND PATCH request containing the artist ID and updated information
//Partial updates allow the request to include only the supplied fields

/**
 * @param {string} artistID
 * @param {Partial<Omit<Artist, 'artist_id'>>}
 * @return {Promise<Artist>}
*/
export async function updateArtist(artistID,artist){
    const response = await fetch(`${API_URL}${artistID}`,{
        method: 'PATCH',
        headers: {
            'Content-type': 'application/json',
        },
        body:JSON.stringify(artist)
    })

            //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to update artist')
        }
    else
        return response.json();
}


//Delete an existing artist from the backend
//Send a delete request using the artist's unique ID

/**
 * @param {string} artistID
 * @return {Promise<void>}
*/
export async function deleteArtist(artistID){
    const response = await fetch(`${API_URL}${artistID}`,{
        method:'DELETE',
    
    });

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to delete artist')
        }
}