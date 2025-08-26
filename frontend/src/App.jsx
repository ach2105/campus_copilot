import Chat from "./components/Chat";

function App() {
  return (
    <div className="App">
      <div style={{ display: 'flex', justifyContent: 'flex-end', padding: '10px 20px', fontSize: '0.9rem', opacity: 0.8 }}>
        Developed by Achyuta Srivatsa and Ananth M Athreya
      </div>
      <Chat />
    </div>
  );
}

export default App;
