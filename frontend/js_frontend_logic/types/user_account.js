/*
User_Account Type Definition:
Documents the expected structure of User_Account data used throughout the frontend

 * @property {string} password_hash: Excluded because it should never returned by both backend and frontend
*/

/**
 * @typedef {Object} User_Account
 * @property {string} user_account_id
 * @property {string | null} customer_id
 * @property {string | null} employee_id
 * @property {string} username
 * @property {string} account_status
 * @property {Date} created_at
*/

