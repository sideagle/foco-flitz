<script>
  // @ts-nocheck
  import { Button } from "bits-ui";
  import foco from "#lib/assets/foco-muted.webp";
  import clouds from "#lib/assets/clouds.webp";
  import close_trees_left from "#lib/assets/close_trees_left.webp";
  import close_trees_right from "#lib/assets/close_trees_right.webp";
  import far_trees_left from "#lib/assets/far_trees_left.webp";
  import far_trees_right from "#lib/assets/far_trees_right.webp";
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
  class="bg-linear-to-b from-[#6EC1F6] to-[#FFF3D6] relative w-screen h-dvh overflow-hidden select-none"
>
  <div
    class="absolute w-full top-[10%] left-1/2 -translate-x-1/2 z-40 flex flex-col justify-between items-center md:top-[4%]"
  >
    <img src={logo} class="w-[90vw] sm:w-md" alt="foco logo on stamp" />
    <Button.Root
      class="py-3 relative -top-6.25 px-4 w-40 select-none active:opacity-100 border-green-700 bg-[#1B6B4A] text-blue-200 border-2 font-bold rounded-3xl opacity-90 transition-opacity hover:opacity-100 cursor-pointer"
      style="font-family: 'Jua';"
    >
      GET STARTED
    </Button.Root>
    <Button.Root
      class="py-3 relative px-4 w-40 -top-6.25 mt-7 select-none active:opacity-100 bg-[#FFFFFFCC] border-green-700 text-[#1B6B4A] border-2 font-bold rounded-3xl opacity-90 transition-opacity hover:opacity-100 cursor-pointer"
      style="font-family: 'Jua';"
    >
      SIGN IN
    </Button.Root>
  </div>

  <!-- Ground: anchored directly to the bottom edge -->
  <img
    src={ground}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute -bottom-10 left-1/2 -translate-x-1/2 w-[130%] max-w-none md:w-[110%] h-[22vh] pointer-events-none"
    style:transform="translate3d({coords.current.x * 50}px, {coords.current.y *
      18}px, 0)"
  />

  <!-- Shared Building + Clouds Anchor Wrapper -->
  <div
    class="absolute bottom-[14vh] lg:bottom-[10vh] left-[47%] -translate-x-1/2 z-10 w-[75vw] max-w-105 md:w-[60vw] md:max-w-162.5 pointer-events-none"
  >
    <!-- Clouds + Chimney Smoke: anchored to the top of foco's box -->
    <img
      src={clouds}
      alt=""
      aria-hidden="true"
      draggable="false"
      class="absolute bottom-[87%] left-[48%] -translate-x-1/2 w-[185%] md:w-[150%] max-w-none pointer-events-none"
      style:transform="translate3d({coords.current.x * -14}px, {coords.current
        .y * -8}px, 0)"
    />

    <!-- Foco: defines the height of the wrapper -->
    <img
      src={foco}
      alt="foco"
      draggable="false"
      class="relative z-10 w-full h-auto pointer-events-none"
      style:transform="translate3d({coords.current.x * 24}px, {coords.current
        .y * 10}px, 0)"
    />
  </div>

  <!-- Far Trees Left: inner edge locked 14vw left of center -->
  <img
    src={far_trees_left}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute bottom-[6vh] right-[calc(50%+12vw)] md:right-[calc(50%+14vw)] z-20 h-[42vh] md:h-[54vh] w-auto max-w-none pointer-events-none"
    style:transform="translate3d({coords.current.x * 50}px, {coords.current.y *
      18}px, 0)"
  />

  <!-- Far Trees Right: inner edge locked 14vw right of center -->
  <img
    src={far_trees_right}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute bottom-[6vh] left-[calc(50%+12vw)] md:left-[calc(50%+14vw)] z-20 h-[42vh] md:h-[54vh] w-auto max-w-none pointer-events-none"
    style:transform="translate3d({coords.current.x * 50}px, {coords.current.y *
      18}px, 0)"
  />

  <!-- Close Trees Left: inner edge locked 18vw left of center -->
  <img
    src={close_trees_left}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute bottom-[4vh] right-[calc(50%+16vw)] md:right-[calc(50%+18vw)] z-30 h-[50vh] md:h-[66vh] w-auto max-w-none pointer-events-none"
    style:transform="translate3d({coords.current.x * 70}px, {coords.current.y *
      22}px, 0)"
  />

  <!-- Close Trees Right: inner edge locked 18vw right of center -->
  <img
    src={close_trees_right}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="absolute bottom-[4vh] left-[calc(50%+16vw)] md:left-[calc(50%+18vw)] z-30 h-[50vh] md:h-[66vh] w-auto max-w-none pointer-events-none"
    style:transform="translate3d({coords.current.x * 70}px, {coords.current.y *
      22}px, 0)"
  />
</div>
