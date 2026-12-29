<script>
  // @ts-nocheck

  import { Button } from "bits-ui";
  let {
    variant = "primary",
    children,
    class: className = "",
    ...restProps
  } = $props();

  const variants = {
    primary:
      "border-green-700 bg-[#1B6B4A] text-blue-200 opacity-100 hover:opacity-90",
    outline:
      "bg-white/85 border-green-700 text-[#1B6B4A] opacity-90 hover:opacity-100",
  };
</script>

<Button.Root
  class="font-['Jua'] group relative inline-flex items-center justify-center overflow-hidden py-3 px-4 w-40 active:opacity-100  border-2 font-bold rounded-3xl transition-all active:scale-95 cursor-pointer ease-out {variants[
    variant
  ]} {className}"
  {...restProps}
>
  <span class="transition-transform duration-200 group-hover:-translate-x-2">
    {@render children?.()}
  </span>
  <svg
    class="absolute right-3.5 h-4 w-4 translate-x-2 opacity-0 transition-all duration-200 group-hover:translate-x-0 group-hover:opacity-100"
    xmlns="http://www.w3.org/2000/svg"
    viewBox="0 0 24 24"
    width="1.2em"
    height="1.2em"
    fill="currentColor"
    style="transform: translateY(-0.04em);"
    aria-hidden="true"
  >
    <path
      d="M14.8,13.58H4.73q-0.65,0-1.11-0.46T3.15,12t0.46-1.11t1.11-0.46H14.8L10.88,6.5Q10.4,6.02 10.4,5.38q0-0.65 0.47-1.13Q11.35,3.8 12,3.8t1.13,0.48l6.6,6.6q0.23,0.22 0.35,0.52T20.2,12t-0.13,0.6t-0.35,0.53L13.1,19.75q-0.48,0.48-1.11,0.48t-1.11-0.48T10.4,18.63t0.47-1.13l3.93-3.93Z"
    />
  </svg>
</Button.Root>
