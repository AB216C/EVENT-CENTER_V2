/*
customer Service:
Handles communication between frontend and the backend
customer API using HTTP requests.
*/

import {Customer} from '../types/customer';

/** @typedef {import('../types/customer.js').Customer} Customer*/
//Backend customer API Configuration
//Define the base URL used for all customer-related API requests

const API_URL = 'http://127.0.0.1:5000/api/customers/';

//Retrieves all customer from the backend.

/** @returns {Promise<Customer[]>} */
export async function getCustomer(){
    const response = await fetch(API_URL)

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to fetch customers')
        }
    else
        return response.json();
}

//Create a New customer
//Send a POST request containing the new customer's information
/**
 * @param {Omit<Customer,'customer_id'>} customer
 * @returns {Promise<Customer>} 
 */
export async function createCustomer(customer){
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-type':'application/json',
        },
        body: JSON.stringify(customer)
    });

        //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to create customer')
        }
    else
        return response.json();

}


//Update an existing customer
//SEND PATCH request containing the customer ID and updated information
//Partial updates allow the request to include only the supplied fields
/**
 * @param {string} customerID
 * @param {Partial<Omit<Customer, 'customer_id'>>}
 * @return {Promise<Customer>}
*/
export async function updateCustomer(customerID,customer){
    const response = await fetch(`${API_URL}${customerID}`,{
        method: 'PATCH',
        headers: {
            'Content-type': 'application/json',
        },
        body:JSON.stringify(customer)
    })

            //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to update customer')
        }
    else
        return response.json();
}


//Delete an existing customer from the backend
//Send a delete request using the customer's unique ID
/**
 * @param {string} customerID
 * @return {Promise<void>}
*/
export async function deleteCustomer(customerID){
    const response = await fetch(`${API_URL}${customerID}`,{
        method:'DELETE',
    
    });

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to delete customer')
        }
}