import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../../api/client";

export default function Login() {

    const navigate = useNavigate();

    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");

    async function login(e) {

        e.preventDefault();

        try {

            const form = new URLSearchParams();

            form.append("username", username);
            form.append("password", password);

            const { data } = await api.post(
                "/users/login",
                form,
                {
                    headers: {
                        "Content-Type":
                            "application/x-www-form-urlencoded",
                    },
                }
            );

            console.log("LOGIN RESPONSE:", data);

            localStorage.setItem(
                "token",
                data.access_token
            );

            console.log("TOKEN:", localStorage.getItem("token"));

            navigate("/");

        } catch {

            alert("Неверный логин или пароль");

        }

    }

    return (

        <div
            style={{
                height: "100vh",
                display: "flex",
                justifyContent: "center",
                alignItems: "center",
                background: "#f3f4f6",
            }}
        >

            <form
                onSubmit={login}
                style={{
                    width: 340,
                    padding: 30,
                    borderRadius: 12,
                    background: "white",
                    boxShadow: "0 0 20px rgba(0,0,0,.08)",
                }}
            >

                <h2>ColdMailer</h2>

                <input
                    placeholder="Логин"
                    value={username}
                    onChange={(e)=>setUsername(e.target.value)}
                    style={{
                        width:"100%",
                        marginTop:20,
                        padding:12
                    }}
                />

                <input
                    type="password"
                    placeholder="Пароль"
                    value={password}
                    onChange={(e)=>setPassword(e.target.value)}
                    style={{
                        width:"100%",
                        marginTop:15,
                        padding:12
                    }}
                />

                <button
                    style={{
                        width:"100%",
                        marginTop:20,
                        padding:12,
                        cursor:"pointer"
                    }}
                >
                    Войти
                </button>

            </form>

        </div>

    );

}
