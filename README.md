# Workbench

Skills, plugins and interactive 3D scenes I have built, shown live at [bishrulhaq.com/workbench](https://bishrulhaq.com/workbench).

The page reads `catalog.json` from the `main` branch of this repository and caches it for ten minutes, so a push here updates the site without a deploy.

## Add an item

1. Put a 1200 px wide WebP in `previews/`.
2. Add an entry to `items` in `catalog.json`:

```json
{
  "slug": "my-thing",
  "type": "skill",
  "name": "My thing",
  "summary": "One or two plain sentences.",
  "image": "previews/my-thing.webp",
  "repo": "https://github.com/bishrulhaq/my-thing",
  "link": "https://bishrulhaq.com/posts/my-thing",
  "install": "the command to install it"
}
```

`repo`, `link` and `install` are optional. A new `type` also needs a label in `types`.

## Credits

Scene previews use map data © OpenStreetMap contributors.
