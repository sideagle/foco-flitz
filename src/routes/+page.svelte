<script>
  // @ts-nocheck
  import Button from "#lib/components/Button.svelte";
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

  const createParallaxMotion = (x, y) =>
    `translate3d(${coords.current.x * x}px, ${coords.current.y * y}px, 0)`;

  const layerBaseClasses =
    "absolute max-w-none pointer-events-none select-none";
</script>

<svelte:window onmousemove={handleMouseMove} onmouseleave={handleMouseLeave} />
<div
  class="bg-linear-to-b from-[#6EC1F6] to-[#FFF3D6] relative w-screen h-dvh overflow-hidden select-none"
>
  <div
    class="absolute w-full top-[10%] left-1/2 -translate-x-1/2 z-40 flex flex-col justify-between items-center md:top-[4%]"
  >
    <img
      src={logo}
      draggable="false"
      class="w-[90vw] sm:w-md"
      alt="foco flitz logo"
    />
    <Button class="-top-6.25 select-none">GET STARTED</Button>
    <Button variant="outline" class="-top-6.25 mt-7 select-none">
      SIGN IN
    </Button>
  </div>

  <!-- Ground: anchored directly to the bottom edge -->
  <img
    src={ground}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="{layerBaseClasses} -bottom-10 left-1/2 -translate-x-1/2 w-[130%] md:w-[110%] h-[22vh]"
    style:transform={createParallaxMotion(50, 18)}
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
      class="{layerBaseClasses} bottom-[87%] left-[48%] -translate-x-1/2 w-[185%] md:w-[150%]"
      style:transform={createParallaxMotion(-14, -8)}
    />

    <!-- Foco: defines the height of the wrapper -->
    <img
      src={foco}
      alt="foco"
      draggable="false"
      class="relative z-10 w-full h-auto pointer-events-none"
      style:transform={createParallaxMotion(24, 10)}
    />
  </div>

  <!-- Far Trees Left: inner edge locked 14vw left of center -->
  <img
    src={far_trees_left}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="{layerBaseClasses} bottom-[9vh] sm:bottom-[7vh] right-[calc(50%+15vw)] md:right-[calc(50%+14vw)] z-20 h-[35vh] md:h-[54vh] w-auto"
    style:transform={createParallaxMotion(50, 18)}
  />

  <!-- Far Trees Right: inner edge locked 14vw right of center -->
  <img
    src={far_trees_right}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="{layerBaseClasses} w-auto bottom-[8vh] sm:bottom-[6vh] left-[calc(50%+15vw)] md:left-[calc(50%+14vw)] z-20 h-[35vh] md:h-[54vh]"
    style:transform={createParallaxMotion(50, 18)}
  />

  <!-- Close Trees Left: inner edge locked 18vw left of center -->
  <img
    src={close_trees_left}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="{layerBaseClasses} bottom-[4vh] sm:bottom-[2vh] right-[calc(50%+17vw)] md:right-[calc(50%+18vw)] z-30 h-[45vh] md:h-[66vh] w-auto"
    style:transform={createParallaxMotion(70, 22)}
  />

  <!-- Close Trees Right: inner edge locked 18vw right of center -->
  <img
    src={close_trees_right}
    alt=""
    aria-hidden="true"
    draggable="false"
    class="{layerBaseClasses} bottom-[6vh] sm:bottom-[4vh] left-[calc(50%+17vw)] md:left-[calc(50%+18vw)] z-30 h-[45vh] md:h-[66vh] w-auto"
    style:transform={createParallaxMotion(70, 22)}
  />
</div>
