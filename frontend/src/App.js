import { BrowserRouter, Routes, Route } from "react-router-dom";
import Recipes from "./pages/Recipes";
import EditRecipe from "./pages/EditRecipe";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/recipes" element={<Recipes />} />
        <Route path="/recipes/:id/edit" element={<EditRecipe />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
