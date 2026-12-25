/*
Employee Service:
Handles communication between frontend and the backend
employee API using HTTP requests.
*/

import {Employee} from '../types/employee';

/** @typedef {import('../types/employee.js').Employee} Employee*/
//Backend employee API Configuration
//Define the base URL used for all employee-related API requests

const API_URL = 'http://127.0.0.1:5000/api/employees/';

//Retrieves all employee from the backend.

/** @returns {Promise<Employee[]>} */
export async function getEmployees(){
    const response = await fetch(API_URL)

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to fetch employees')
        }
    else
        return response.json();
}

//Create a New employee
//Send a POST request containing the new employee's information
/**
 * @param {Omit<Employee,'employee_id'>} employee
 * @returns {Promise<Employee>} 
 */
export async function createEmployee(employee){
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-type':'application/json',
        },
        body: JSON.stringify(employee)
    });

        //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to create employee')
        }
    else
        return response.json();

}


//Update an existing employee
//SEND PATCH request containing the employee ID and updated information
//Partial updates allow the request to include only the supplied fields
/**
 * @param {string} employeeID
 * @param {Partial<Omit<Employee, 'employee_id'>>}
 * @return {Promise<Employee>}
*/
export async function updateEmployee(employeeID,employee){
    const response = await fetch(`${API_URL}${employeeID}`,{
        method: 'PATCH',
        headers: {
            'Content-type': 'application/json',
        },
        body:JSON.stringify(employee)
    })

            //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to update employee')
        }
    else
        return response.json();
}


//Delete an existing employee from the backend
//Send a delete request using the employee's unique ID
/**
 * @param {string} employeeID
 * @return {Promise<void>}
*/
export async function deleteEmployee(employeeID){
    const response = await fetch(`${API_URL}${employeeID}`,{
        method:'DELETE',
    
    });

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to delete employee')
        }
}