import React,{useState} from 'react';
export default function Register(){
 const [form,setForm]=useState({username:'',first_name:'',last_name:'',email:'',password:''});
 const update=e=>setForm({...form,[e.target.name]:e.target.value});
 return <main className="register"><h1>Create your account</h1><form onSubmit={e=>{e.preventDefault();alert('Connect this form to Django /register/ to create the account.')}}>
 {Object.entries({username:'Username',first_name:'First Name',last_name:'Last Name',email:'Email',password:'Password'}).map(([key,label])=><label key={key}>{label}<input name={key} type={key==='password'?'password':key==='email'?'email':'text'} value={form[key]} onChange={update} required/></label>)}
 <button>Register</button></form></main>
}
