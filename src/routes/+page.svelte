<script>
  // @ts-nocheck
  import { Button } from "bits-ui";
  import foco from "#lib/assets/foco.webp";
  import clouds from "#lib/assets/clouds.webp";
  import close_trees from "#lib/assets/close_trees.webp";
  import far_trees from "#lib/assets/far_trees.webp";
  import ground from "#lib/assets/ground.webp";
  import logo from "#lib/assets/logo.png";
  import { Spring } from "svelte/motion";

  let { data } = $props();

  const coords = new Spring(
    { x: 0, y: 0 },
    {
      stiffness: 0.025,
      damping: 0.55,
    },
  );

  function handleMouseMove(e) {
    const x = e.clientX / window.innerWidth - 0.5;
    const y = e.clientY / window.innerHeight - 0.5;
    coords.target = { x, y };
  }

  function handleMouseLeave() {
    coords.target = { x: 0, y: 0 };
  }
</script>

<svelte:window onmousemove={handleMouseMove} onmouseleave={handleMouseLeave} />
<div
  class="bg-linear-to-t from-cyan-200 to-blue-300 relative w-screen h-dvh overflow-hidden select-none"
>
  <div
    class="absolute w-full top-[20%] left-1/2 -translate-x-1/2 z-40 flex flex-col justify-between items-center md:top-[4%]"
  >
    <img src={logo} class="w-[90vw] md:w-md" alt="foco logo on stamp" />
    <Button.Root
      class="py-3 relative -top-6.25 px-4 w-40 select-none active:opacity-100 border-green-700 bg-green-600 text-blue-200 border-2 font-bold rounded-3xl opacity-90 transition-opacity hover:opacity-100 cursor-pointer"
      style="font-family: 'Jua';"
    >
      GET STARTED
    </Button.Root>
    <Button.Root
      class="py-3 relative px-4 w-40 -top-6.25 mt-7 select-none active:opacity-100 border-green-700 text-green-600 border-2 font-bold rounded-3xl opacity-90 transition-opacity hover:opacity-100 cursor-pointer"
      style="font-family: 'Jua';"
    >
      SIGN IN
    </Button.Root>
  </div>

  <!-- Clouds: anchored near the top -->
  <img
    src={clouds}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute bottom-[26%] sm:bottom-[32%] md:bottom-[40%] lg:bottom-[50%] left-[45%] -translate-x-1/2 w-[140%] max-w-none md:w-[90%] pointer-events-none"
    style:transform="translate3d({coords.current.x * -14}px, {coords.current.y *
      -8}px, 0)"
  />

  <!-- Ground: anchored directly to the bottom edge -->
  <img
    src={ground}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute -bottom-10 left-1/2 -translate-x-1/2 w-[130%] max-w-none md:w-[110%] h-[22vh] object-cover pointer-events-none"
    style:transform="translate3d({coords.current.x * 50}px, {coords.current.y *
      18}px, 0)"
  />

  <!-- House (foco): anchored relative to the ground -->
  <img
    src={foco}
    alt="foco"
    draggable="false"
    class="absolute bottom-[7vh] left-[47%] -translate-x-1/2 z-10 w-[75vw] max-w-[420px] md:w-[60vw] md:max-w-[700px] pointer-events-none"
    style:transform="translate3d({coords.current.x * 24}px, {coords.current.y *
      10}px, 0)"
  />

  <!-- Far trees: anchored to the bottom -->
  <img
    src={far_trees}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute bottom-[6vh] left-1/2 -translate-x-1/2 z-20 w-[150%] max-w-none md:w-[115%] pointer-events-none"
    style:transform="translate3d({coords.current.x * 50}px, {coords.current.y *
      18}px, 0)"
  />

  <!-- Close trees: anchored to the bottom, framing the edges -->
  <img
    src={close_trees}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute bottom-[4vh] left-1/2 -translate-x-1/2 z-30 w-[165%] max-w-none md:w-[118%] pointer-events-none"
    style:transform="translate3d({coords.current.x * 70}px, {coords.current.y *
      22}px, 0)"
  />
</div>
