import { mount } from 'svelte';
import './app.css';

// ?v=2 -> Fassung 2 (Tonband + Diaprojektor, src/v2). Standard bleibt die bisherige Fassung.
const v2 = new URLSearchParams(location.search).get('v') === '2';
const App = v2 ? (await import('./v2/V2App.svelte')).default : (await import('./App.svelte')).default;
mount(App, { target: document.getElementById('app') });
