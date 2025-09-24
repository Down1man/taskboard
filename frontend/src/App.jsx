import React, {useState, useEffect} from 'react'
import axios from 'axios'

const API = 'http://127.0.0.1:8000'

function Auth({onLogin}) {
  const [email,setEmail]=useState('')
  const [pass,setPass]=useState('')
  const [mode,setMode]=useState('login')
  async function submit(e){
    e.preventDefault()
    if(mode==='register'){
      await axios.post(API+'/register', {email, password: pass})
      alert('Registered — now login')
      setMode('login')
      return
    }
    const form = new URLSearchParams()
    form.append('username', email)
    form.append('password', pass)
    const res = await axios.post(API+'/token', form)
    const token = res.data.access_token
    localStorage.setItem('token', token)
    onLogin(token)
  }
  return (<form onSubmit={submit} className="auth">
    <h3>{mode==='login'?'Login':'Register'}</h3>
    <input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)} />
    <input placeholder="password" type="password" value={pass} onChange={e=>setPass(e.target.value)} />
    <button type="submit">{mode==='login'?'Login':'Register'}</button>
    <div style={{marginTop:10}}>
      <button type="button" onClick={()=>setMode(mode==='login'?'register':'login')}>Switch to {mode==='login'?'Register':'Login'}</button>
    </div>
  </form>)
}

function Boards({token}) {
  const [boards, setBoards] = useState([])
  const [title, setTitle] = useState('')
  useEffect(()=>{
    axios.get(API+'/boards', {headers:{Authorization:'Bearer '+token}})
      .then(r=>setBoards(r.data)).catch(()=>setBoards([]))
  },[token])
  async function createBoard(e){
    e.preventDefault()
    if(!title) return
    const res = await axios.post(API+'/boards', {title}, {headers:{Authorization:'Bearer '+token}})
    setBoards(prev=>[...prev, res.data])
    setTitle('')
  }
  return (<div className="boards">
    <h2>Your boards</h2>
    <form onSubmit={createBoard}>
      <input placeholder="Board title" value={title} onChange={e=>setTitle(e.target.value)} />
      <button>Create</button>
    </form>
    <ul>
      {boards.map(b=> <li key={b.id}>{b.title} ({b.lists?.length ?? 0} lists)</li>)}
    </ul>
  </div>)
}

export default function App(){
  const [token, setToken] = useState(localStorage.getItem('token'))
  return (<div className="app">
    <h1>TaskBoard (Demo)</h1>
    {!token ? <Auth onLogin={t=>setToken(t)} /> : <Boards token={token} />}
  </div>)
}
