import React, { useEffect, useMemo, useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Briefcase, CheckCircle2, Clock, ShieldCheck, Star, UserPlus, Wrench, Zap } from 'lucide-react';
import './style.css';

const AUTH_API = import.meta.env.VITE_AUTH_API_URL || 'http://localhost:8002';
const REQUEST_API = import.meta.env.VITE_REQUEST_API_URL || 'http://localhost:8000';

const statusLabel = {
  pending: 'Disponível',
  accepted: 'Aceito',
  in_progress: 'Em atendimento',
  finished: 'Finalizado',
  cancelled: 'Cancelado'
};

function App() {
  const [view, setView] = useState('home');
  const [authMode, setAuthMode] = useState('login');
  const [user, setUser] = useState(() => JSON.parse(localStorage.getItem('servicehub_user') || 'null'));
  const [token, setToken] = useState(() => localStorage.getItem('servicehub_token') || '');
  const [message, setMessage] = useState('');

  useEffect(() => {
    if (user) setView(user.role === 'provider' ? 'provider' : 'customer');
  }, []);

  function saveSession(data) {
    localStorage.setItem('servicehub_user', JSON.stringify(data.user));
    localStorage.setItem('servicehub_token', data.token);
    setUser(data.user);
    setToken(data.token);
    setView(data.user.role === 'provider' ? 'provider' : 'customer');
  }

  function logout() {
    localStorage.clear(); setUser(null); setToken(''); setView('home'); setMessage('');
  }

  return <>
    <Header user={user} setView={setView} logout={logout} />
    {message && <div className="toast">{message}</div>}
    {view === 'home' && <Home setView={setView} setAuthMode={setAuthMode} />}
    {view === 'auth' && <Auth authMode={authMode} setAuthMode={setAuthMode} saveSession={saveSession} setMessage={setMessage} />}
    {view === 'customer' && <CustomerDashboard user={user} setMessage={setMessage} />}
    {view === 'provider' && <ProviderDashboard user={user} setMessage={setMessage} />}
  </>;
}

function Header({ user, setView, logout }) {
  return <header className="header">
    <div className="brand"><span className="brand-icon"><Zap size={20}/></span>ServiceHub</div>
    <nav>
      <button onClick={() => setView('home')}>Início</button>
      {!user && <button onClick={() => setView('auth')}>Entrar</button>}
      {user && <button onClick={() => setView(user.role === 'provider' ? 'provider' : 'customer')}>Painel</button>}
      {user && <button className="outline" onClick={logout}>Sair</button>}
    </nav>
  </header>;
}

function Home({ setView, setAuthMode }) {
  const openAuth = (mode) => { setAuthMode(mode); setView('auth'); };
  return <main>
    <section className="hero">
      <div className="hero-copy">
        <span className="eyebrow">Serviços sob demanda, sem complicação</span>
        <h1>Conecte clientes e profissionais em poucos cliques.</h1>
        <p>Uma plataforma moderna para solicitar, aceitar e acompanhar serviços com agilidade, segurança e organização.</p>
        <div className="hero-actions">
          <button className="primary" onClick={() => openAuth('register')}>Começar agora</button>
          <button className="secondary" onClick={() => openAuth('login')}>Já tenho conta</button>
        </div>
        <div className="metrics">
          <strong>24h</strong><span>fluxo digital</span><strong>2 perfis</strong><span>cliente e prestador</span><strong>100%</strong><span>online</span>
        </div>
      </div>
      <div className="hero-card glass">
        <div className="card-top"><Wrench/><span>Serviço disponível</span></div>
        <h3>Instalação elétrica residencial</h3>
        <p>Cliente precisa de atendimento no Centro. Urgência alta.</p>
        <div className="status-row"><span className="badge high">Alta prioridade</span><span className="price">Aceitar</span></div>
      </div>
    </section>

    <section className="features">
      <Feature icon={<UserPlus/>} title="Cadastro inteligente" text="Clientes e prestadores acessam painéis próprios." />
      <Feature icon={<Briefcase/>} title="Painel de oportunidades" text="Profissionais visualizam serviços disponíveis e escolhem os atendimentos." />
      <Feature icon={<Clock/>} title="Acompanhamento" text="Status claro do pedido do início ao fim." />
      <Feature icon={<ShieldCheck/>} title="Fluxo organizado" text="Pedidos, aceite e histórico em uma única experiência." />
    </section>
  </main>;
}

function Feature({ icon, title, text }) { return <article className="feature">{icon}<h3>{title}</h3><p>{text}</p></article>; }

function Auth({ authMode, setAuthMode, saveSession, setMessage }) {
  const [form, setForm] = useState({ name:'', email:'', password:'', role:'customer', specialty:'' });
  const isRegister = authMode === 'register';
  async function submit(e) {
    e.preventDefault();
    const endpoint = isRegister ? '/auth/register' : '/auth/login';
    const payload = isRegister ? form : { email: form.email, password: form.password };
    const res = await fetch(AUTH_API + endpoint, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify(payload) });
    const data = await res.json();
    if (!res.ok) { setMessage(data.detail || 'Não foi possível concluir.'); return; }
    if (isRegister) {
      setMessage('Cadastro criado. Faça login para acessar seu painel.');
      setAuthMode('login');
      return;
    }
    saveSession(data);
    setMessage('Login realizado com sucesso.');
  }
  return <section className="auth-wrap">
    <div className="auth-side">
      <span className="eyebrow">Acesse sua operação</span>
      <h2>{isRegister ? 'Crie sua conta' : 'Entre na plataforma'}</h2>
      <p>{isRegister ? 'Escolha seu perfil e comece a usar o ServiceHub.' : 'Entre para solicitar serviços ou aceitar novos atendimentos.'}</p>
    </div>
    <form className="panel form" onSubmit={submit}>
      {isRegister && <input placeholder="Nome completo" value={form.name} onChange={e=>setForm({...form,name:e.target.value})}/>} 
      <input placeholder="E-mail" type="email" value={form.email} onChange={e=>setForm({...form,email:e.target.value})}/>
      <input placeholder="Senha" type="password" value={form.password} onChange={e=>setForm({...form,password:e.target.value})}/>
      {isRegister && <select value={form.role} onChange={e=>setForm({...form,role:e.target.value})}><option value="customer">Sou cliente</option><option value="provider">Sou prestador</option></select>}
      {isRegister && form.role === 'provider' && <input placeholder="Especialidade. Ex: Elétrica, Limpeza, Frete" value={form.specialty} onChange={e=>setForm({...form,specialty:e.target.value})}/>} 
      <button className="primary full">{isRegister ? 'Criar conta' : 'Entrar'}</button>
      <button type="button" className="link" onClick={()=>setAuthMode(isRegister?'login':'register')}>{isRegister ? 'Já tenho conta' : 'Criar uma conta'}</button>
    </form>
  </section>;
}

function CustomerDashboard({ user, setMessage }) {
  const [requests, setRequests] = useState([]);
  const [form, setForm] = useState({ phone:'', service_type:'', description:'', urgency:'media', address:'' });
  const load = async () => {
    const res = await fetch(`${REQUEST_API}/requests/customer/${user.id}`); setRequests(await res.json());
  };
  useEffect(()=>{ if(user) load(); }, [user]);
  async function create(e) {
    e.preventDefault();
    const payload = { ...form, customer_id:user.id, customer_name:user.name };
    const res = await fetch(`${REQUEST_API}/requests`, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(payload) });
    if (!res.ok) { setMessage('Erro ao solicitar serviço.'); return; }
    setMessage('Solicitação enviada para prestadores disponíveis.');
    setForm({ phone:'', service_type:'', description:'', urgency:'media', address:'' });
    load();
  }
  return <section className="dashboard">
    <DashboardHero title={`Olá, ${user.name}`} subtitle="Solicite serviços e acompanhe cada etapa do atendimento." />
    <div className="grid two">
      <form className="panel form" onSubmit={create}>
        <h3>Novo serviço</h3>
        <input placeholder="Telefone" value={form.phone} onChange={e=>setForm({...form,phone:e.target.value})}/>
        <select value={form.service_type} onChange={e=>setForm({...form,service_type:e.target.value})}><option value="">Tipo de serviço</option><option>Elétrica</option><option>Hidráulica</option><option>Limpeza</option><option>Frete</option><option>Instalação</option></select>
        <input placeholder="Endereço do atendimento" value={form.address} onChange={e=>setForm({...form,address:e.target.value})}/>
        <select value={form.urgency} onChange={e=>setForm({...form,urgency:e.target.value})}><option value="baixa">Baixa urgência</option><option value="media">Média urgência</option><option value="alta">Alta urgência</option></select>
        <textarea placeholder="Descreva o que você precisa" value={form.description} onChange={e=>setForm({...form,description:e.target.value})}/>
        <button className="primary full">Solicitar serviço</button>
      </form>
      <RequestList title="Meus pedidos" requests={requests} empty="Você ainda não solicitou serviços." />
    </div>
  </section>;
}

function ProviderDashboard({ user, setMessage }) {
  const [available, setAvailable] = useState([]);
  const [mine, setMine] = useState([]);
  const load = async () => {
    const [a, m] = await Promise.all([fetch(`${REQUEST_API}/requests/available`), fetch(`${REQUEST_API}/requests/provider/${user.id}`)]);
    setAvailable(await a.json()); setMine(await m.json());
  };
  useEffect(()=>{ if(user) load(); }, [user]);
  async function accept(id) {
    const res = await fetch(`${REQUEST_API}/requests/${id}/accept`, { method:'PATCH', headers:{'Content-Type':'application/json'}, body:JSON.stringify({provider_id:user.id, provider_name:user.name}) });
    setMessage(res.ok ? 'Serviço aceito com sucesso.' : 'Serviço não está mais disponível.');
    load();
  }
  async function update(id, status) {
    await fetch(`${REQUEST_API}/requests/${id}/status`, { method:'PATCH', headers:{'Content-Type':'application/json'}, body:JSON.stringify({status}) });
    setMessage('Status atualizado.'); load();
  }
  return <section className="dashboard">
    <DashboardHero title={`Painel do prestador`} subtitle={`${user.name}${user.specialty ? ' • ' + user.specialty : ''}`} />
    <div className="grid two">
      <div className="panel"><h3>Serviços disponíveis</h3>{available.length===0 && <p className="muted">Nenhum serviço disponível agora.</p>}{available.map(r=><ServiceCard key={r.id} request={r} action={<button className="primary" onClick={()=>accept(r.id)}>Aceitar</button>} />)}</div>
      <div className="panel"><h3>Meus atendimentos</h3>{mine.length===0 && <p className="muted">Você ainda não aceitou serviços.</p>}{mine.map(r=><ServiceCard key={r.id} request={r} action={<div className="actions"><button onClick={()=>update(r.id,'in_progress')}>Em atendimento</button><button onClick={()=>update(r.id,'finished')}>Finalizar</button></div>} />)}</div>
    </div>
  </section>;
}

function DashboardHero({ title, subtitle }) { return <div className="dash-hero"><div><span className="eyebrow">ServiceHub</span><h2>{title}</h2><p>{subtitle}</p></div><div className="rating"><Star/><strong>4.9</strong><span>experiência premium</span></div></div>; }

function RequestList({ title, requests, empty }) { return <div className="panel"><h3>{title}</h3>{requests.length===0 && <p className="muted">{empty}</p>}{requests.map(r=><ServiceCard key={r.id} request={r}/>)}</div>; }

function ServiceCard({ request, action }) {
  return <article className="service-card">
    <div className="service-head"><strong>{request.service_type}</strong><span className={`badge ${request.priority}`}>{statusLabel[request.status] || request.status}</span></div>
    <p>{request.description}</p>
    <small>{request.address} • {request.customer_name}</small>
    {request.provider_name && <small><CheckCircle2 size={14}/> Prestador: {request.provider_name}</small>}
    <div className="service-foot"><span>Urgência: {request.urgency}</span>{action}</div>
  </article>;
}

createRoot(document.getElementById('root')).render(<App />);
