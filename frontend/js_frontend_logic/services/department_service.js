/*
Department Service:
Handles communication between frontend and the backend
department API using HTTP requests.
*/

import {Department} from '../types/department';

/** @typedef {import('../types/department.js').Department} Department*/
//Backend department API Configuration
//Define the base URL used for all department-related API requests

const API_URL = 'http://127.0.0.1:5000/api/departments/';

//Retrieves all department from the backend.

/** @returns {Promise<Department[]>} */
export async function getDepartments(){
    const response = await fetch(API_URL)

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to fetch departments')
        }
    else
        return response.json();
}

//Create a New department
//Send a POST request containing the new department's information
/**
 * @param {Omit<Department,'department_id'>} department
 * @returns {Promise<Department>} 
 */
export async function createDepartment(department){
    const response = await fetch(API_URL, {
        method: 'POST',
        headers: {
            'Content-type':'application/json',
        },
        body: JSON.stringify(department)
    });

        //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to create department')
        }
    else
        return response.json();

}


//Update an existing department
//SEND PATCH request containing the department ID and updated information
//Partial updates allow the request to include only the supplied fields
/**
 * @param {string} departmentID
 * @param {Partial<Omit<Department, 'department_id'>>}
 * @return {Promise<Department>}
*/
export async function updateDepartment(departmentID,department){
    const response = await fetch(`${API_URL}${departmentID}`,{
        method: 'PATCH',
        headers: {
            'Content-type': 'application/json',
        },
        body:JSON.stringify(department)
    })

            //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to update department')
        }
    else
        return response.json();
}


//Delete an existing department from the backend
//Send a delete request using the department's unique ID
/**
 * @param {string} departmentID
 * @return {Promise<void>}
*/
export async function deleteDepartment(departmentID){
    const response = await fetch(`${API_URL}${departmentID}`,{
        method:'DELETE',
    
    });

    //Check whether the backend successfully processed the request
    if(!response.ok)
        {
            throw new Error('Failed to delete department')
        }
}