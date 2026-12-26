/*
song Service: Song
Handles communication between frontend and the backend
song API using HTTP requests.
*/

// import {Song} from '../types/song';

/** @typedef {import('../types/song.js').Song} Song*/
//Backend song API Configuration
//Define the base URL used for all song-related API requests

const API_URL = 'http://127.0.0.1:5000/api/songs/';

//Retrieves all song from the backend.

/** @returns {Promise<Song[]>} */
export async function getSongs(){
    const response = await fetch(API_URL)

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to fetch songs')
        }
    else
        return response.json();
}

//Create a New song
//Send a POST request containing the new song's information
/**
 * @param {Omit<Song,'song_id'>} song
 * @returns {Promise<Song>} 
 */
export async function createSong(song){
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-type':'application/json',
        },
        body: JSON.stringify(song)
    });

        //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to create song')
        }
    else
        return response.json();

}


//Update an existing song
//SEND PATCH request containing the song ID and updated information
//Partial updates allow the request to include only the supplied fields
/**
 * @param {string} songID
 * @param {Partial<Omit<Song, 'song_id'>>}
 * @return {Promise<Song>}
*/
export async function updateSong(songID,song){
    const response = await fetch(`${API_URL}${songID}`,{
        method: 'PATCH',
        headers: {
            'Content-type': 'application/json',
        },
        body:JSON.stringify(song)
    })

            //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to update song')
        }
    else
        return response.json();
}


//Delete an existing song from the backend
//Send a delete request using the song's unique ID
/**
 * @param {string} songID
 * @return {Promise<void>}
*/
export async function deleteSong(songID){
    const response = await fetch(`${API_URL}${songID}`,{
        method:'DELETE',
    
    });

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to delete song')
        }
}