import React from 'react'; import {Routes,Route,Link} from 'react-router-dom';
import Register from './components/Register/Register.jsx';
const dealers=[{id:1,name:'Best Cars of Kansas City',state:'Kansas'},{id:2,name:'Best Cars of Wichita',state:'Kansas'},{id:3,name:'Best Cars of Dallas',state:'Texas'}];
function Home(){return <main><h1>Best Cars Dealerships</h1><p>Find a dealership and read customer reviews.</p>{dealers.map(d=><p key={d.id}><Link to={'/dealer/'+d.id}>{d.name} — {d.state}</Link></p>)}</main>}
function Dealer(){return <main><h1>Dealership details</h1><p>Customer reviews and dealer information are available through the Django API.</p></main>}
export default function App(){return <><header><Link to="/">BEST CARS</Link><Link to="/register">Sign up</Link></header><Routes><Route path="/" element={<Home/>}/><Route path="/dealer/:id" element={<Dealer/>}/><Route path="/register" element={<Register/>}/></Routes></>}
