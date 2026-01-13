const API_BASE = "http://127.0.0.1:8000/api";

export const getRecipes = async () => {
  const res = await fetch(`${API_BASE}/recipes`);
  return res.json();
};

export const createRecipe = async (recipe) => {
  const res = await fetch(`${API_BASE}/recipes`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(recipe),
  });

  return res.json();
};
