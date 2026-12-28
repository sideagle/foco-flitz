<script>
  import "./layout.css";
  import favicon from "#lib/assets/favicon.svg";
  import "@fontsource/jua";
  import foco from "#lib/assets/foco-muted.webp";
  import clouds from "#lib/assets/clouds.webp";
  import close_trees_left from "#lib/assets/close_trees_left.webp";
  import close_trees_right from "#lib/assets/close_trees_right.webp";
  import far_trees_left from "#lib/assets/far_trees_left.webp";
  import far_trees_right from "#lib/assets/far_trees_right.webp";
  import ground from "#lib/assets/ground.webp";

  let { children } = $props();
</script>

<svelte:head>
  <title>FocoFlitz</title>
  <meta
    name="description"
    content="FocoFlitz is the number one app to get notified when your favorite foods are avaliable at Foco!"
  />
  <link rel="icon" href={favicon} />

  <link rel="preload" as="image" href={foco} fetchpriority="high" />
  <link rel="preload" as="image" href={ground} fetchpriority="high" />
  <link rel="preload" as="image" href={clouds} />
  <link rel="preload" as="image" href={far_trees_left} />
  <link rel="preload" as="image" href={far_trees_right} />
  <link rel="preload" as="image" href={close_trees_left} />
  <link rel="preload" as="image" href={close_trees_right} />
</svelte:head>

{@render children()}
