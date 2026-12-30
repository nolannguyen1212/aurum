import { Box, ButtonBase, CircularProgress, Typography } from "@mui/material";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { fetchMenuItems } from "../../api/menu";
import { MENU_CATEGORIES } from "../../constants/menuCategories";
import { useAddToCart } from "../../hooks/useAddToCart";
import { PLACEHOLDER_IMAGE } from "../../lib/placeholderImage";
import { MenuItem } from "../../type";

const PAPER = "#FFFCF5";
const INK = "#2B231C";
const GOLD = "#B8933D";

interface MenuBookProps {
  category?: string;
  name?: string;
}

const SectionTitle = ({ title }: { title: string }) => (
  <Box sx={{ textAlign: "center", mb: 3, mt: 1 }}>
    <Box sx={{ display: "flex", alignItems: "center", gap: 2, justifyContent: "center" }}>
      <Box sx={{ height: "1px", width: { xs: 40, sm: 90 }, bgcolor: GOLD }} />
      <Typography variant="h5" sx={{ color: INK, letterSpacing: "0.14em", textTransform: "uppercase", fontSize: { xs: 18, sm: 22 } }}>
        {title}
      </Typography>
      <Box sx={{ height: "1px", width: { xs: 40, sm: 90 }, bgcolor: GOLD }} />
    </Box>
  </Box>
);

const Dish = ({ item, onAdd }: { item: MenuItem; onAdd: (item: MenuItem) => void }) => (
  <Box sx={{ display: "flex", gap: 2, breakInside: "avoid", mb: 3.5 }}>
    <Box
      component={Link}
      to={`/menu/${item.id}`}
      sx={{ flexShrink: 0, width: 72, height: 72, borderRadius: "50%", overflow: "hidden", border: `1px solid ${GOLD}`, display: "block" }}
    >
      <Box
        component="img"
        src={item.image_upload_url || PLACEHOLDER_IMAGE}
        alt={item.name}
        loading="lazy"
        onError={(event: React.SyntheticEvent<HTMLImageElement>) => {
          event.currentTarget.onerror = null;
          event.currentTarget.src = PLACEHOLDER_IMAGE;
        }}
        sx={{ width: "100%", height: "100%", objectFit: "cover", display: "block" }}
      />
    </Box>
    <Box sx={{ flexGrow: 1, minWidth: 0 }}>
      <Box sx={{ display: "flex", alignItems: "baseline", gap: 1 }}>
        <Typography
          component={Link}
          to={`/menu/${item.id}`}
          sx={{ color: INK, fontWeight: 700, textDecoration: "none", fontSize: 17, "&:hover": { color: "secondary.dark" } }}
        >
          {item.name}
          {item.is_chef_special && (
            <Box component="span" sx={{ color: GOLD, ml: 0.75 }} title="Chef's special">
              ✦
            </Box>
          )}
        </Typography>
        <Box sx={{ flexGrow: 1, borderBottom: `2px dotted ${GOLD}`, opacity: 0.6, transform: "translateY(-4px)", minWidth: 12 }} />
        <Typography sx={{ color: INK, fontWeight: 700, fontSize: 17 }}>${Number(item.price).toFixed(0)}</Typography>
      </Box>
      <Typography sx={{ color: "text.secondary", fontStyle: "italic", fontSize: 14, lineHeight: 1.5, mt: 0.25 }}>
        {item.description}
      </Typography>
      <ButtonBase
        disabled={!item.available}
        onClick={() => onAdd(item)}
        sx={{
          mt: 0.75,
          fontSize: 11,
          fontWeight: 700,
          letterSpacing: "0.12em",
          textTransform: "uppercase",
          color: "secondary.dark",
          borderBottom: "1px solid transparent",
          "&:hover": { borderBottomColor: GOLD },
          "&.Mui-disabled": { color: "text.disabled" },
        }}
      >
        {item.available ? "+ Add to order" : "Unavailable"}
      </ButtonBase>
    </Box>
  </Box>
);

export const MenuBook = ({ category, name }: MenuBookProps) => {
  const [items, setItems] = useState<MenuItem[] | null>(null);
  const addToCart = useAddToCart();

  useEffect(() => {
    fetchMenuItems({ pageSize: 200, category, name })
      .then((data) => setItems(data.results))
      .catch((error) => console.error("Failed to fetch menu items:", error));
  }, [category, name]);

  if (!items) {
    return (
      <Box sx={{ display: "flex", justifyContent: "center", py: 8 }}>
        <CircularProgress color="secondary" />
      </Box>
    );
  }

  const sections = [...MENU_CATEGORIES, ...new Set(items.map((item) => item.category))]
    .filter((title, index, all) => all.indexOf(title) === index)
    .map((title) => ({ title, dishes: items.filter((item) => item.category === title) }))
    .filter((section) => section.dishes.length > 0);

  return (
    <Box
      sx={{
        bgcolor: PAPER,
        border: `1px solid ${GOLD}`,
        outline: `1px solid ${GOLD}`,
        outlineOffset: -8,
        boxShadow: "0 18px 40px rgba(28, 22, 17, 0.12)",
        px: { xs: 3, sm: 7 },
        py: { xs: 5, sm: 8 },
      }}
    >
      <Box sx={{ textAlign: "center", mb: { xs: 5, sm: 7 } }}>
        <Typography sx={{ color: GOLD, letterSpacing: "0.3em", fontSize: 12, fontWeight: 700 }}>FIRE · SMOKE · SALT</Typography>
        <Typography variant="h3" sx={{ color: INK, letterSpacing: "0.22em", mt: 1, fontSize: { xs: 34, sm: 46 } }}>
          AURUM
        </Typography>
        <Typography sx={{ color: "text.secondary", fontStyle: "italic", mt: 1 }}>Grill House &amp; Kitchen · The Menu</Typography>
      </Box>

      {sections.length === 0 && (
        <Typography sx={{ textAlign: "center", color: "text.secondary", py: 4 }}>No dishes found.</Typography>
      )}

      {sections.map((section) => (
        <Box key={section.title} sx={{ mb: { xs: 5, sm: 7 } }}>
          <SectionTitle title={section.title} />
          <Box sx={{ columnCount: { xs: 1, md: 2 }, columnGap: { md: 8 } }}>
            {section.dishes.map((item) => (
              <Dish key={item.id} item={item} onAdd={addToCart} />
            ))}
          </Box>
        </Box>
      ))}

      <Typography sx={{ textAlign: "center", color: GOLD, letterSpacing: "0.2em", fontSize: 12 }}>✦ ✦ ✦</Typography>
    </Box>
  );
};
