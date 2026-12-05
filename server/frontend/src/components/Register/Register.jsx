import React, { useState } from "react";
import "./Register.css";

const Register = () => {
    const [username, setUsername] = useState("");
    const [firstName, setFirstName] = useState("");
    const [lastName, setLastName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [message, setMessage] = useState("");

    const register = async (event) => {
        event.preventDefault();

        try {
            const response = await fetch("/djangoapp/register", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                credentials: "same-origin",
                body: JSON.stringify({
                    userName: username,
                    firstName: firstName,
                    lastName: lastName,
                    email: email,
                    password: password
                })
            });

            const data = await response.json();

            if (response.ok && data.status === "Authenticated") {
                sessionStorage.setItem("username", username);
                setMessage("Registration successful!");
                window.location.href = "/";
            } else {
                setMessage(data.message || "Registration failed.");
            }
        } catch (error) {
            setMessage("Unable to register. Please try again.");
        }
    };

    return (
        <div>
            <nav className="register-navbar">
                <h2>AutoHub Dealerships</h2>
                <div>
                    <a href="/">Home</a>
                    <a href="/about">About Us</a>
                    <a href="/contact">Contact Us</a>
                    <a href="/login">Login</a>
                    <a href="/register" className="active">Sign-up</a>
                </div>
            </nav>

            <div className="register-container">
                <h1>Sign-up</h1>
                <p>Create your AutoHub account</p>

                <form onSubmit={register}>
                    <label htmlFor="username">Username</label>
                    <input
                        id="username"
                        type="text"
                        placeholder="Enter username"
                        value={username}
                        onChange={(e) => setUsername(e.target.value)}
                        required
                    />

                    <label htmlFor="firstName">First Name</label>
                    <input
                        id="firstName"
                        type="text"
                        placeholder="Enter first name"
                        value={firstName}
                        onChange={(e) => setFirstName(e.target.value)}
                        required
                    />

                    <label htmlFor="lastName">Last Name</label>
                    <input
                        id="lastName"
                        type="text"
                        placeholder="Enter last name"
                        value={lastName}
                        onChange={(e) => setLastName(e.target.value)}
                        required
                    />

                    <label htmlFor="email">Email</label>
                    <input
                        id="email"
                        type="email"
                        placeholder="Enter email address"
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        required
                    />

                    <label htmlFor="password">Password</label>
                    <input
                        id="password"
                        type="password"
                        placeholder="Enter password"
                        value={password}
                        onChange={(e) => setPassword(e.target.value)}
                        required
                    />

                    <button type="submit">Register</button>

                    {message && <p role="status">{message}</p>}
                </form>

                <p>
                    Already have an account?
                    <a href="/login"> Login</a>
                </p>
            </div>
        </div>
    );
};

export default Register;
