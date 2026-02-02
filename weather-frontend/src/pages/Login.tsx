import React, { useState } from "react"
import { Link, useNavigate } from "react-router-dom"
import axios from "axios"

import logo from "../assets/logo1.png"
import earth from "../assets/earth.png"
import visible from "../assets/visible.png"
import visibility from "../assets/visibility.png"

const Login = () => {
  const [username, setUsername] = useState("")
  const [password, setPassword] = useState("")
  const [error, setError] = useState("")
  const [showPassword, setShowPassword] = useState(false)

  const navigate = useNavigate()
  const passwordRef = import.meta.env.VITE_TEST_REF ? null : React.useRef<HTMLInputElement>(null)

  const handleLogin = async () => {
    try {
      const res = await axios.post("http://127.0.0.1:8000/authorities/login", {
        username,
        password,
      })

      // ✅ login ผ่าน
      localStorage.setItem("logged_in", "true")
      localStorage.setItem("username", username)

      navigate("/healthchecks")
    } catch (err: any) {
      setError("Username หรือ Password ไม่ถูกต้อง")
    }
  }

  const handleKeyDown = (e: React.KeyboardEvent, type: "username" | "password") => {
    if (e.key === "Enter") {
      e.preventDefault()
      if (type === "username") {
        passwordRef?.current?.focus()
      } else {
        handleLogin()
      }
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-900">
      <div className="max-w-4xl w-full grid grid-cols-1 md:grid-cols-2 gap-10 items-center px-6">

        {/* Left */}
        <div className="flex justify-center">
          <Link to="/">
            <img src={earth} alt="Energy" />
          </Link>
        </div>

        {/* Login Card */}
        <div className="bg-white rounded-2xl shadow-xl p-10 w-full max-w-md mx-auto">
          <div className="flex flex-col items-center mb-8">
            <img src={logo} alt="Smart Energy" className="w-40" />
          </div>

          {/* Error */}
          {error && (
            <p className="text-red-500 text-sm mb-6 text-center">
              {error}
            </p>
          )}

          {/* Username */}
          <div className="mb-6">
            <label className="block text-base text-slate-600 mb-2">
              Username
            </label>
            <input
              type="text"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              onKeyDown={(e) => handleKeyDown(e, "username")}
              className="w-full border border-slate-300 rounded-lg px-6 py-4 text-lg"
              placeholder="Enter username"
            />
          </div>

          {/* Password */}
          <div className="mb-8 relative">
            <label className="block text-base text-slate-600 mb-2">
              Password
            </label>
            <div className="relative">
              <input
                ref={passwordRef}
                type={showPassword ? "text" : "password"}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                onKeyDown={(e) => handleKeyDown(e, "password")}
                className="w-full border border-slate-300 rounded-lg px-6 py-4 text-lg pr-12"
                placeholder="Enter password"
              />
              <button
                type="button"
                onClick={() => setShowPassword(!showPassword)}
                className="absolute right-4 top-1/2 -translate-y-1/2 w-6 h-6 opacity-60 hover:opacity-100 transition-opacity"
              >
                <img src={showPassword ? visibility : visible} alt="Toggle Password" />
              </button>
            </div>
          </div>

          <button
            onClick={handleLogin}
            className="w-full bg-blue-600 hover:bg-blue-700 text-white py-4 rounded-full font-bold text-lg transition shadow-lg"
          >
            Login
          </button>
        </div>
      </div>
    </div>
  )
}

export default Login
