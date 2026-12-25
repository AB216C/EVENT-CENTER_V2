/*
user_account Service:
Handles communication between frontend and the backend
user_account API using HTTP requests.
*/

import {User_Account} from '../types/user_account';

/** @typedef {import('..types/user_account.js').User_Account} User_Account*/
//Backend user_account API Configuration
//Define the base URL used for all user_account-related API requests

const API_URL = 'http://127.0.0.1:5000/api/user_accounts/';

//Retrieves all user_account from the backend.

/** @returns {Promise<User_Account[]>} */
export async function getUser_Account(){
    const response = await fetctch(API_URL)

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to fetch user_accounts')
        }
    else
        return response.json();
}

//Create a New user_account
//Send a POST request containing the new user_account's information
/**
 * @param {Omit<User_Account,'user_account_id'>} user_account
 * @returns {Promise<User_Account>} 
 */
export async function createUser_Account(user_account){
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-type':'application/json',
        },
        body: JSON.stringify(user_account)
    });

        //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to create user_account')
        }
    else
        return response.json();

}


//Update an existing user_account
//SEND PATCH request containing the user_account ID and updated information
//Partial updates allow the request to include only the supplied fields
/**
 * @param {string} user_accountID
 * @param {Partial<Omit<User_Account, 'user_account_id'>>}
 * @return {Promise<User_Account>}
*/
export async function updateUser_Account(user_accountID,user_account){
    const response = await fetch(`${API_URL}${user_accountID}`,{
        method: 'PATCH',
        headers: {
            'Content-type': 'application/json',
        },
        body:JSON.stringify(user_account)
    })

            //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to update user_account')
        }
    else
        return response.json();
}


//Delete an existing user_account from the backend
//Send a delete request using the user_account's unique ID
/**
 * @param {string} user_accountID
 * @return {Promise<void>}
*/
export async function deleteUser_Account(user_accountID){
    const response = await fetch(`${API_URL}${user_accountID}`,{
        method:'DELETE',
    
    });

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to delete user_account')
        }
}