<script>
  import "./layout.css";
  import favicon from "#lib/assets/favicon.svg";
  import "@fontsource/jua";
  import foco from "#lib/assets/foco.webp";
  import clouds from "#lib/assets/clouds.webp";
  import close_trees from "#lib/assets/close_trees.webp";
  import far_trees from "#lib/assets/far_trees.webp";
  import ground from "#lib/assets/ground.webp";

  let { children } = $props();
</script>

<svelte:head>
  <link rel="icon" href={favicon} />

  <link rel="preload" as="image" href={foco} fetchpriority="high" />
  <link rel="preload" as="image" href={ground} fetchpriority="high" />
  <link rel="preload" as="image" href={clouds} />
  <link rel="preload" as="image" href={far_trees} />
  <link rel="preload" as="image" href={close_trees} />
</svelte:head>

{@render children()}
