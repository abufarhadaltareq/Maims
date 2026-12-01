<template>
  <div class="home-page font-brand text-brand-text">

    <!-- ===== Responsive featured collection hero ===== -->
    <section
      v-if="isHomePage && siteStore.heroEnabled && heroSlides.length"
      class="hero-gallery relative isolate w-full overflow-hidden bg-transparent text-white"
      :style="{
        '--hero-accent': siteStore.heroAccent,
        '--hero-height': 'calc(100svh - var(--header-height, 72px))',
      }"
      aria-label="Featured collections"
      aria-roledescription="carousel"
    >
      <div class="hero-gallery-stage relative isolate overflow-hidden">
        <div class="hero-gallery-backdrop absolute inset-0" aria-hidden="true">
          <template v-for="(slide, index) in heroSlides" :key="slide.id || index">
            <img
              v-if="slide.image_url"
              :src="slide.image_url"
              alt=""
              class="hero-gallery-fill absolute inset-0 h-full w-full object-cover"
              :class="{ 'hero-gallery-fill-active': index === currentSlide }"
              :aria-hidden="index !== currentSlide"
              decoding="async"
            />
            <video
              v-if="slide.media_type === 'video' && slide.video_url"
              :src="slide.video_url"
              :poster="slide.image_url || undefined"
              class="hero-gallery-media absolute inset-0 h-full w-full object-contain"
              :class="{ 'hero-gallery-media-active': index === currentSlide }"
              :aria-hidden="index !== currentSlide"
              :autoplay="index === currentSlide"
              muted loop playsinline preload="metadata"
              :aria-label="slide.title || `Hero video ${index + 1}`"
            ></video>
            <img
              v-else
              :src="slide.image_url"
              :alt="slide.title || `Hero image ${index + 1}`"
              class="hero-gallery-media absolute inset-0 h-full w-full object-contain"
              :class="{ 'hero-gallery-media-active': index === currentSlide }"
              :aria-hidden="index !== currentSlide"
              decoding="async"
            />
          </template>
        </div>
      </div>
      <div v-if="heroSlides.length > 1" class="hero-gallery-dots" role="group" aria-label="Choose hero image">
        <button
          v-for="(slide, index) in heroSlides"
          :key="`hero-dot-${slide.id || index}`"
          type="button"
          class="hero-gallery-dot"
          :class="{ 'hero-gallery-dot-active': index === currentSlide }"
          :aria-label="`Show slide ${index + 1} of ${heroSlides.length}`"
          :aria-pressed="index === currentSlide"
          @click="currentSlide = index"
        ></button>
      </div>
    </section>

    <nav
      v-if="isHomePage && mainCategories.length"
      aria-label="Main categories"
      class="main-category-slider mx-auto mt-4 max-w-[1500px] px-4 py-6 sm:mt-6 sm:px-7 sm:py-8"
    >
      <div class="main-category-slider-inner">
        <div ref="mainCategoriesTrack" class="main-category-track no-scrollbar">
          <router-link
            v-for="(category, index) in mainCategories"
            :key="'main-category-' + category.id"
            :to="`/category/${category.slug}`"
            class="main-category-card group"
            :style="{ '--card-index': index }"
          >
            <span class="main-category-image-wrap">
              <img
                v-if="category.image_url || category.children?.find((child) => child.image_url)?.image_url"
                :src="category.image_url || category.children.find((child) => child.image_url).image_url"
                :alt="category.name"
                class="main-category-image"
                loading="lazy"
                decoding="async"
              />
              <span v-else class="main-category-fallback">{{ category.name }}</span>
            </span>
            <span class="main-category-name">{{ category.name }}</span>
          </router-link>
        </div>
        <div v-if="mainCategories.length > 4" class="main-category-controls">
          <button type="button" @click="scrollMainCategories(-1)" aria-label="Previous categories">←</button>
          <button type="button" @click="scrollMainCategories(1)" aria-label="Next categories">→</button>
        </div>
      </div>
    </nav>

    <section v-if="isHomePage && (galleryLoading || galleryImages.length)" class="home-gallery-section mx-auto max-w-[1500px] px-4 pb-7 sm:px-7 sm:pb-10">
      <div class="mb-4 flex items-end justify-between border-b border-black pb-3 sm:mb-6">
        <div>
          <p class="mb-1 text-[10px] font-semibold uppercase tracking-[0.2em] text-gray-500 sm:text-xs">A visual edit</p>
          <h2 class="text-xl font-semibold tracking-tight sm:text-2xl">Featured Gallery</h2>
        </div>
        <span v-if="galleryImages.length > 1" class="pb-0.5 text-xs text-gray-500">Swipe to explore <span aria-hidden="true">→</span></span>
      </div>
      <div v-if="galleryLoading" class="home-gallery-track no-scrollbar" aria-label="Loading featured gallery">
        <div v-for="i in 3" :key="`home-gallery-placeholder-${i}`" class="home-gallery-placeholder"></div>
      </div>
      <div v-else-if="galleryImages.length" class="home-gallery-track no-scrollbar" aria-label="Featured image gallery">
        <div
          v-for="(image, index) in galleryImages"
          :key="'home-gallery-' + image.id"
          class="home-gallery-card"
          :style="{ '--card-index': index }"
          role="group"
          :aria-label="`Gallery image ${index + 1}`"
        >
          <div class="home-gallery-image">
            <img
              :src="image.image_url"
              alt=""
              class="home-gallery-photo"
              loading="lazy"
              decoding="async"
            />
          </div>
        </div>
      </div>
    </section>

    <section v-if="isHomePage" id="latest-products" class="mx-auto max-w-[1500px] px-4 pb-7 sm:px-7 sm:pb-10">
      <div class="mb-4 flex items-center justify-between border-b border-black pb-3 sm:mb-6">
        <router-link to="/new-arrivals" class="text-xl font-semibold tracking-tight transition hover:opacity-70 sm:text-2xl">
          New Arrivals
        </router-link>
        <div class="flex items-center gap-3">
          <router-link to="/new-arrivals" class="hidden text-xs font-semibold uppercase tracking-wide text-gray-600 hover:text-black sm:block">View all</router-link>
          <div class="flex items-center gap-2">
            <button @click="scrollNewArrivals(-1)" class="flex h-9 w-9 items-center justify-center border border-black/20 hover:bg-black hover:text-white" aria-label="Previous new arrivals">←</button>
            <button @click="scrollNewArrivals(1)" class="flex h-9 w-9 items-center justify-center border border-black/20 hover:bg-black hover:text-white" aria-label="Next new arrivals">→</button>
          </div>
        </div>
      </div>
      <div v-if="isLoading" class="grid grid-cols-2 gap-3 sm:grid-cols-4 lg:grid-cols-5">
        <div v-for="i in 5" :key="i" class="aspect-[3/4] animate-pulse bg-gray-100"></div>
      </div>
      <div v-else-if="products.length" ref="newArrivalsTrack" class="no-scrollbar flex snap-x snap-mandatory gap-3 overflow-x-auto pb-2">
        <ProductCard
          v-for="product in newestProducts.slice(0, 12)"
          :key="product.id"
          :product="product"
          class="w-[calc(50%-6px)] shrink-0 snap-start sm:w-[calc(33.333%-8px)] lg:w-[calc(25%-9px)] xl:w-[calc(20%-10px)]"
        />
      </div>
      <p v-else class="py-8 text-sm text-gray-500">No new arrivals yet.</p>
    </section>

    <section v-if="isHomePage" class="mx-auto max-w-[1500px] px-4 py-7 sm:px-7 sm:py-10">
      <h2 class="mb-4 border-b border-black pb-3 text-xl font-semibold tracking-tight sm:mb-6 sm:text-2xl">Shop by Category</h2>
      <div v-if="showcaseLoading" class="category-showcase-grid" aria-label="Loading categories">
        <div v-for="i in 2" :key="`category-placeholder-${i}`" class="aspect-[4/5] animate-pulse bg-gray-100"></div>
      </div>
      <div v-else-if="showcase.length" class="category-showcase-grid">
        <router-link
          v-for="entry in showcase"
          :key="'category-' + entry.category.id"
          :to="`/category/${entry.category.slug}`"
          class="category-showcase-card group flex min-w-0 flex-col"
        >
          <div class="category-showcase-image relative aspect-[4/5] w-full overflow-hidden bg-gray-100">
            <img
              :src="entry.category.image_url || entry.products[0]?.get_thumbnail || entry.products[0]?.get_image || 'https://placehold.co/600x750?text=Category'"
              :alt="entry.category.name"
              class="absolute inset-0 h-full w-full object-cover object-center transition-transform duration-700 ease-out group-hover:scale-[1.035]"
              loading="lazy"
              decoding="async"
            />
            <span class="category-showcase-shade absolute inset-0" aria-hidden="true"></span>
          </div>
          <div class="flex items-center justify-between gap-2 pt-3">
            <h3 class="truncate text-sm font-medium text-black">{{ entry.category.name }}</h3>
            <span aria-hidden="true" class="text-base transition-transform group-hover:translate-x-1">→</span>
          </div>
        </router-link>
      </div>
    </section>

    <!-- Category and collection browsing -->
    <section v-if="!isHomePage" id="latest-products" v-reveal class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-10 pb-4">
      <div class="flex flex-col md:flex-row justify-between items-start md:items-end gap-3 mb-6">
        <div>
          <p class="text-[11px] uppercase tracking-[0.3em] text-brand-accent font-bold mb-1.5">Just landed</p>
          <h2 class="text-2xl sm:text-3xl font-extrabold tracking-tight text-gradient-brand">{{ categoryTitle }}</h2>
          <p class="text-gray-500 text-sm mt-1">{{ products.length }} products</p>
        </div>
        <div class="flex items-center gap-4">
          <router-link to="/new-arrivals" class="text-sm font-bold text-brand-accent hover:underline whitespace-nowrap">
            View all →
          </router-link>
          <router-link v-if="config.enableTrackingPage" to="/order-history" class="text-sm font-semibold underline text-gray-500 hover:text-gray-800 whitespace-nowrap">
            Track order
          </router-link>
        </div>
      </div>

      <!-- Deshi-besh style browsing layout: sticky filter sidebar + product grid. -->
      <div v-if="categorySlug" class="grid grid-cols-1 lg:grid-cols-[240px_1fr] gap-8 items-start">
        <div class="hidden lg:block sticky top-32 max-h-[calc(100vh-9rem)] overflow-y-auto pr-2">
          <FilterSidebar
            :sizes="facets.sizes" :colors="facets.colors" :lengths="facets.lengths" :fabrics="facets.fabrics"
            :selected="filters" :has-active="hasActiveFilters" :active-colors="filters.colors"
            @toggle-size="toggleFilter('sizes', $event)" @toggle-color="toggleFilter('colors', $event)"
            @toggle-length="toggleFilter('lengths', $event)" @toggle-fabric="toggleFilter('fabrics', $event)"
            @clear="clearFilters"
          />
        </div>
        <div class="min-w-0">
          <!-- Mobile filter toggle -->
          <button
            type="button" @click="mobileFilters = !mobileFilters"
            class="lg:hidden w-full mb-4 flex items-center justify-between border border-gray-200 rounded-xl px-4 py-3 text-sm font-bold"
          >
            <span>Filters{{ activeFilterCount ? ` (${activeFilterCount})` : '' }}</span>
            <span>{{ mobileFilters ? '−' : '+' }}</span>
          </button>
          <div v-show="mobileFilters" class="lg:hidden mb-4 border border-gray-100 rounded-2xl p-4">
            <FilterSidebar
              :sizes="facets.sizes" :colors="facets.colors" :lengths="facets.lengths" :fabrics="facets.fabrics"
              :selected="filters" :has-active="hasActiveFilters" :active-colors="filters.colors"
              @toggle-size="toggleFilter('sizes', $event)" @toggle-color="toggleFilter('colors', $event)"
              @toggle-length="toggleFilter('lengths', $event)" @toggle-fabric="toggleFilter('fabrics', $event)"
              @clear="clearFilters"
            />
          </div>

          <div v-if="isLoading" class="grid grid-cols-2 sm:grid-cols-3 gap-4 sm:gap-5">
            <div v-for="i in 8" :key="'sk-'+i" class="rounded-2xl overflow-hidden border border-gray-100 bg-white">
              <div class="aspect-[3/4] bg-gray-100 animate-pulse"></div>
              <div class="p-3.5 space-y-2">
                <div class="h-3.5 bg-gray-100 rounded animate-pulse w-3/4"></div>
                <div class="h-3.5 bg-gray-100 rounded animate-pulse w-1/2"></div>
              </div>
            </div>
          </div>
          <div v-else-if="products.length === 0" class="text-center py-12 text-gray-500 border border-dashed rounded-2xl bg-gray-50/60">
            <p class="font-bold text-slate-800">No matches for these filters</p>
            <p class="text-sm mt-1 mb-4">Try removing a size or color.</p>
            <button type="button" @click="clearFilters" class="text-sm font-bold bg-[var(--color-brand)] text-white px-5 py-2.5 rounded-full">Clear filters</button>
          </div>
          <div v-else class="grid grid-cols-2 sm:grid-cols-3 gap-4 sm:gap-5">
            <ProductCard v-for="product in products" :key="product.id" :product="product" />
          </div>
        </div>
      </div>
      <template v-else>
      <div v-if="isLoading" class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4 sm:gap-5">
        <div v-for="i in 8" :key="'sk-'+i" class="rounded-2xl overflow-hidden border border-gray-100 bg-white">
          <div class="aspect-[3/4] bg-gray-100 animate-pulse"></div>
          <div class="p-3.5 space-y-2">
            <div class="h-3.5 bg-gray-100 rounded animate-pulse w-3/4"></div>
            <div class="h-3.5 bg-gray-100 rounded animate-pulse w-1/2"></div>
          </div>
        </div>
      </div>
      <div v-else-if="products.length === 0" class="text-center py-12 text-gray-500 border border-dashed rounded-2xl bg-gray-50/60">No items found in this section yet.</div>
      <div v-else class="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-4 gap-4 sm:gap-5">
        <ProductCard v-for="product in products.slice(0, 8)" :key="product.id" :product="product" />
      </div>
      </template>
    </section>



  </div>
</template>

<script setup>
import { ref, computed, onMounted, onBeforeUnmount, watch } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'
import ProductCard from '../components/ProductCard.vue'
import FilterSidebar from '../components/FilterSidebar.vue'
import { BRAND_CONFIG } from '../brand.config.js'
import { useSiteStore } from '../stores/site'

const route = useRoute()
const siteStore = useSiteStore()
const config = ref(BRAND_CONFIG)
const products = ref([])
const isLoading = ref(true)
const categorySlug = ref(route.params.category_slug || '')
const categoryTitle = ref('New Arrivals')
const heroSlides = ref([])
const showcase = ref([])
const showcaseLoading = ref(true)
const galleryImages = ref([])
const galleryLoading = ref(true)
const mainCategories = ref([])
const mainCategoriesTrack = ref(null)
const newArrivalsTrack = ref(null)
const newestProducts = computed(() => [...products.value].sort(
  (a, b) => new Date(b.date_added || 0) - new Date(a.date_added || 0)
))

// Deshi-besh style filters (category pages).
const filters = ref({ sizes: [], colors: [], lengths: [], fabrics: [] })
const facets = ref({ sizes: [], colors: [], lengths: [], fabrics: [] })
const mobileFilters = ref(false)
const hasActiveFilters = computed(() =>
  filters.value.sizes.length + filters.value.colors.length +
  filters.value.lengths.length + filters.value.fabrics.length > 0
)
const activeFilterCount = computed(() =>
  filters.value.sizes.length + filters.value.colors.length +
  filters.value.lengths.length + filters.value.fabrics.length
)

const toggleFilter = (key, value) => {
  const list = filters.value[key]
  const i = list.findIndex((v) => String(v).toLowerCase() === String(value).toLowerCase())
  if (i >= 0) list.splice(i, 1)
  else list.push(value)
  fetchLatestProducts()
}
const clearFilters = () => {
  filters.value = { sizes: [], colors: [], lengths: [], fabrics: [] }
  fetchLatestProducts()
}
const isHomePage = computed(() => route.path === '/')

const currentSlide = ref(0)
let sliderInterval = null

// Scroll-reveal directive: elements start hidden and lift in
// when they enter the viewport. Optional value = stagger delay (ms).
const vReveal = {
  mounted(el, binding) {
    el.classList.add('reveal-init')
    if (typeof binding.value === 'number') {
      el.style.transitionDelay = `${binding.value}ms`
    }
    const io = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          el.classList.remove('reveal-init')
          el.classList.add('reveal-in')
          observer.unobserve(el)
        }
      })
    }, { threshold: 0.08, rootMargin: '0px 0px -6% 0px' })
    el._revealIO = io
    io.observe(el)
  },
  unmounted(el) {
    el._revealIO?.disconnect()
    el._revealIO = null
  },
}

const fallbackSlides = () => {
  const imgs = config.value.heroImages || []
  return imgs.map((image_url, i) => ({
    id: `fallback-${i}`,
    title: i === 0 ? config.value.heroBannerTitle : config.value.heroBannerTitle,
    subtitle: i === 0 ? config.value.heroBannerSubtitle : '',
    button_text: 'Shop Latest Drop',
    button_link: '#latest-products',
    image_url,
  }))
}

const fetchHeroSlides = async () => {
  try {
    const res = await axios.get('/api/v1/hero-slides/')
    const slides = Array.isArray(res.data) ? res.data.filter((s) => s.image_url || s.video_url) : []
    heroSlides.value = slides.length ? slides : fallbackSlides()
  } catch (e) {
    console.warn('Hero slides fallback to brand config:', e?.message)
    heroSlides.value = fallbackSlides()
  } finally {
    if (currentSlide.value >= heroSlides.value.length) currentSlide.value = 0
  }
}

const fetchGalleryImages = async () => {
  if (!isHomePage.value) {
    galleryLoading.value = false
    return
  }
  galleryLoading.value = true
  try {
    const res = await axios.get('/api/v1/homepage-gallery/')
    galleryImages.value = Array.isArray(res.data) ? res.data : []
  } catch (e) {
    console.error('Error loading homepage gallery:', e)
    galleryImages.value = []
  } finally {
    galleryLoading.value = false
  }
}

const fetchShowcase = async () => {
  if (!isHomePage.value) {
    showcaseLoading.value = false
    return
  }
  showcaseLoading.value = true
  try {
    const res = await axios.get('/api/v1/category-showcase/')
    showcase.value = Array.isArray(res.data) ? res.data : []
  } catch (e) {
    console.error('Error loading category showcase:', e)
    showcase.value = []
  } finally {
    showcaseLoading.value = false
  }
}

const fetchMainCategories = async () => {
  if (!isHomePage.value) return
  try {
    const res = await axios.get('/api/v1/categories/?homepage=true')
    mainCategories.value = Array.isArray(res.data) ? res.data : []
  } catch (e) {
    console.error('Error loading main categories:', e)
    mainCategories.value = []
  }
}

const fetchFacets = async () => {
  if (!categorySlug.value) { facets.value = { sizes: [], colors: [], lengths: [], fabrics: [] }; return }
  try {
    const res = await axios.get(`/api/v1/facets/?category=${categorySlug.value}`)
    facets.value = { sizes: [], colors: [], lengths: [], fabrics: [], ...(res.data || {}) }
  } catch (e) {
    facets.value = { sizes: [], colors: [], lengths: [], fabrics: [] }
  }
}

const startImageRotation = () => {
  if (sliderInterval) clearInterval(sliderInterval)
  const interval = (siteStore.heroRotation || 5) * 1000
  sliderInterval = setInterval(() => {
    if (siteStore.heroAutoplay && heroSlides.value && heroSlides.value.length > 1) {
      currentSlide.value = (currentSlide.value + 1) % heroSlides.value.length
    }
  }, interval)
}

const scrollNewArrivals = (direction) => {
  newArrivalsTrack.value?.scrollBy({
    left: direction * newArrivalsTrack.value.clientWidth * 0.8,
    behavior: 'smooth',
  })
}

const scrollMainCategories = (direction) => {
  mainCategoriesTrack.value?.scrollBy({
    left: direction * mainCategoriesTrack.value.clientWidth * 0.8,
    behavior: 'smooth',
  })
}

const fetchLatestProducts = async () => {
  isLoading.value = true
  try {
    const params = new URLSearchParams()
    if (categorySlug.value) params.set('category', categorySlug.value)
    const f = filters.value
    if (categorySlug.value && f.sizes.length) params.set('size', f.sizes.join(','))
    if (categorySlug.value && f.colors.length) params.set('color', f.colors.join(','))
    if (categorySlug.value && f.lengths.length) params.set('length', f.lengths.join(','))
    if (categorySlug.value && f.fabrics.length) params.set('fabric', f.fabrics.join(','))
    const qs = params.toString() ? `?${params.toString()}` : ''
    const response = await axios.get(`/api/v1/products/${qs}`)
    products.value = response.data.results || response.data.products || (Array.isArray(response.data) ? response.data : [])
    categoryTitle.value = categorySlug.value ? categorySlug.value.replace(/-/g, ' ') : 'New Arrivals'
  } catch (error) {
    console.error('Error loading products:', error)
    products.value = []
  } finally {
    isLoading.value = false
  }
}

onMounted(async () => {
  fetchShowcase()
  fetchGalleryImages()
  await fetchHeroSlides()
  siteStore.fetchHero()
  siteStore.fetchSettings()
  fetchFacets()
  fetchLatestProducts()
  fetchMainCategories()
  startImageRotation()
})

watch(() => route.params.category_slug, (newSlug) => {
  categorySlug.value = newSlug || ''
  clearFiltersSilent()
  fetchFacets()
  fetchLatestProducts()
})

watch(() => siteStore.heroRotation, startImageRotation)

const clearFiltersSilent = () => {
  filters.value = { sizes: [], colors: [], lengths: [], fabrics: [] }
}

watch(() => route.path, (p) => {
  if (p === '/') {
    fetchShowcase()
    fetchGalleryImages()
    fetchMainCategories()
  }
})

onBeforeUnmount(() => {
  if (sliderInterval) clearInterval(sliderInterval)
})
</script>

<style scoped>
.hero-gallery {
  position: relative;
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  height: var(--hero-height, calc(100svh - var(--header-height, 72px)));
  min-height: min(28rem, var(--hero-height, calc(100svh - var(--header-height, 72px))));
  background: #d7d0c4;
}

.hero-gallery-has-panel {
  grid-template-columns: minmax(0, 1.8fr) minmax(15rem, 0.5fr);
  background: #111827;
}

.hero-gallery-stage {
  min-width: 0;
  min-height: 0;
  height: 100%;
  background: #d7d0c4;
}

.hero-gallery-backdrop {
  z-index: 0;
  overflow: hidden;
  background: #d7d0c4;
}

.hero-gallery-fill {
  z-index: 0;
  opacity: 0;
  filter: blur(24px);
  transform: scale(1.12);
  transition: opacity 500ms ease;
}

.hero-gallery-fill-active {
  opacity: 0.72;
}

.hero-gallery-media {
  z-index: 1;
  opacity: 0;
  transition: opacity 500ms ease;
  filter: drop-shadow(0 12px 40px rgb(0 0 0 / 20%));
}

.hero-gallery-media-active {
  opacity: 1;
}

.hero-gallery-dots {
  position: absolute;
  z-index: 2;
  right: 0;
  bottom: clamp(0.9rem, 2.5svh, 1.5rem);
  left: 0;
  display: flex;
  justify-content: center;
  gap: 0.55rem;
  pointer-events: none;
}

.hero-gallery-dot {
  width: 0.45rem;
  height: 0.45rem;
  flex: 0 0 auto;
  padding: 0;
  border: 1px solid rgb(255 255 255 / 90%);
  border-radius: 999px;
  background: rgb(43 36 29 / 42%);
  box-shadow: 0 1px 5px rgb(0 0 0 / 35%);
  cursor: pointer;
  pointer-events: auto;
  transition: width 250ms ease, background-color 250ms ease, transform 250ms ease;
}

.hero-gallery-dot:hover {
  transform: scale(1.2);
}

.hero-gallery-dot-active {
  width: 1.25rem;
  background: #d7bc83;
}

.main-category-slider {
  perspective: 1300px;
}

.main-category-slider-inner {
  display: flex;
  align-items: center;
  gap: 0.75rem;
}

.main-category-track {
  display: flex;
  min-width: 0;
  flex: 1;
  gap: clamp(0.9rem, 2vw, 1.6rem);
  overflow-x: auto;
  overflow-y: hidden;
  padding: 0.75rem 0.2rem 1rem;
  scroll-snap-type: x mandatory;
  scroll-padding-inline: 0.25rem;
  perspective: 1100px;
}

.main-category-controls {
  display: flex;
  flex: 0 0 auto;
  gap: 0.5rem;
}

.main-category-controls button {
  display: flex;
  width: 2.5rem;
  height: 2.5rem;
  align-items: center;
  justify-content: center;
  border: 1px solid rgb(0 0 0 / 20%);
  border-radius: 50%;
  transition: color 180ms ease, background-color 180ms ease;
}

.main-category-controls button:hover {
  background: #111;
  color: #fff;
}

.main-category-card {
  display: flex;
  flex: 0 0 clamp(10.5rem, 19vw, 15rem);
  min-width: 0;
  flex-direction: column;
  gap: 0.65rem;
  color: inherit;
  text-align: center;
  text-decoration: none;
  scroll-snap-align: start;
  transform: perspective(900px) rotateY(-5deg);
  transform-style: preserve-3d;
  animation: category-card-float 5s ease-in-out infinite;
  animation-delay: calc(var(--card-index, 0) * -0.45s);
  transition: filter 350ms ease, transform 350ms ease;
}

.main-category-card:hover,
.main-category-card:focus-visible {
  z-index: 1;
  filter: drop-shadow(0 1rem 0.8rem rgb(0 0 0 / 17%));
  transform: perspective(900px) rotateY(0deg) rotateX(3deg) translateY(-0.2rem);
}

.main-category-image-wrap {
  position: relative;
  display: block;
  aspect-ratio: 4 / 5;
  overflow: hidden;
  border: 1px solid rgb(118 90 44 / 18%);
  border-radius: 0.8rem;
  background: #f3ece0;
  box-shadow: 0 0.7rem 1.4rem rgb(66 48 26 / 14%);
  transform: translateZ(0);
}

.main-category-image-wrap::after {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg, rgb(255 255 255 / 14%), transparent 45%, rgb(0 0 0 / 8%));
  content: "";
  pointer-events: none;
}

.main-category-image {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  transform: translateZ(10px) scale(1.01);
  transition: transform 550ms cubic-bezier(0.2, 0.75, 0.25, 1);
}

.main-category-card:hover .main-category-image,
.main-category-card:focus-visible .main-category-image {
  transform: translateZ(18px) scale(1.06);
}

.main-category-fallback {
  display: flex;
  width: 100%;
  height: 100%;
  align-items: center;
  justify-content: center;
  padding: 1rem;
  color: #6b7280;
  font-size: 1rem;
  font-weight: 500;
}

.main-category-name {
  overflow: hidden;
  color: #2b241d;
  font-size: 0.75rem;
  font-weight: 600;
  text-overflow: ellipsis;
  text-transform: uppercase;
  white-space: nowrap;
}

.category-showcase-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 17rem), 1fr));
  gap: clamp(1rem, 2vw, 1.5rem);
}

.category-showcase-card {
  color: inherit;
  text-decoration: none;
  transform: perspective(1200px) translateZ(0);
  transform-style: preserve-3d;
  transition: transform 350ms cubic-bezier(0.2, 0.75, 0.25, 1), filter 350ms ease;
}

.category-showcase-card:hover,
.category-showcase-card:focus-visible {
  z-index: 1;
  filter: drop-shadow(0 1rem 0.8rem rgb(66 48 26 / 17%));
  transform: perspective(1200px) rotateX(2deg) translateY(-0.25rem);
}

.category-showcase-card:focus-visible {
  outline: 2px solid #a88958;
  outline-offset: 4px;
}

.category-showcase-image {
  isolation: isolate;
  border: 1px solid rgb(118 90 44 / 16%);
  border-radius: 0.8rem;
  box-shadow: 0 0.8rem 1.6rem rgb(66 48 26 / 12%);
  transform-style: preserve-3d;
}

.category-showcase-image img {
  transform: translateZ(0);
  transition: transform 650ms cubic-bezier(0.2, 0.75, 0.25, 1);
}

.category-showcase-card:hover .category-showcase-image img,
.category-showcase-card:focus-visible .category-showcase-image img {
  transform: translateZ(10px) scale(1.055);
}

.category-showcase-shade {
  background: linear-gradient(180deg, transparent 55%, rgb(0 0 0 / 12%) 100%);
  pointer-events: none;
}

.home-gallery-section {
  perspective: 1400px;
}

.home-gallery-track {
  display: flex;
  gap: clamp(1rem, 2.2vw, 2rem);
  overflow-x: auto;
  overflow-y: hidden;
  padding: 0.75rem 0.15rem 1.25rem;
  scroll-snap-type: x mandatory;
  scroll-padding-inline: 0.25rem;
  perspective: 1200px;
}

.home-gallery-card {
  position: relative;
  flex: 0 0 clamp(15rem, 29vw, 25rem);
  min-width: 0;
  scroll-snap-align: start;
  transform: perspective(1100px) rotateY(-3deg);
  transform-style: preserve-3d;
  transition: transform 450ms cubic-bezier(0.2, 0.75, 0.25, 1), filter 450ms ease;
  animation: category-card-float 5s ease-in-out infinite;
  animation-delay: calc(var(--card-index, 0) * -0.5s);
}

.home-gallery-card:hover {
  z-index: 1;
  filter: drop-shadow(0 1.25rem 1rem rgb(0 0 0 / 16%));
  transform: perspective(1100px) rotateY(0deg) rotateX(2deg) translateY(-0.25rem);
}

.home-gallery-image {
  position: relative;
  aspect-ratio: 4 / 5;
  overflow: hidden;
  border: 1px solid rgb(118 90 44 / 16%);
  border-radius: 0.8rem;
  background: #f3ece0;
  isolation: isolate;
  box-shadow: 0 0.75rem 1.5rem rgb(0 0 0 / 12%);
}

.home-gallery-photo {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  transform: translateZ(12px) scale(1.015);
  transition: transform 700ms cubic-bezier(0.2, 0.75, 0.25, 1);
}

.home-gallery-card:hover .home-gallery-photo {
  transform: translateZ(20px) scale(1.055);
}

.home-gallery-placeholder {
  aspect-ratio: 4 / 5;
  flex: 0 0 clamp(15rem, 29vw, 25rem);
  border-radius: 0.8rem;
  background: #f3ece0;
  animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

@keyframes category-card-float {
  0%, 100% { translate: 0 0; }
  50% { translate: 0 -6px; }
}

@media (max-width: 639px) {
  .hero-gallery {
    min-height: min(24rem, var(--hero-height, calc(100svh - var(--header-height, 72px))));
  }

  .main-category-card {
    flex-basis: min(64vw, 15rem);
    transform: none;
  }

  .main-category-card:hover,
  .main-category-card:focus-visible {
    transform: translateY(-0.15rem);
  }

  .main-category-controls {
    display: none;
  }

  .home-gallery-card,
  .home-gallery-placeholder {
    flex-basis: min(74vw, 20rem);
  }

  .category-showcase-grid {
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 14rem), 1fr));
    gap: 1rem;
  }

  .hero-gallery-dots {
    bottom: 0.85rem;
  }

  .home-gallery-card {
    transform: none;
  }

  .home-gallery-card:hover {
    transform: translateY(-0.2rem);
  }
}

@media (prefers-reduced-motion: reduce) {
  .hero-gallery-media,
  .hero-gallery-fill,
  .hero-gallery-dot,
  .main-category-card,
  .main-category-image,
  .category-showcase-card,
  .category-showcase-image img,
  .home-gallery-card,
  .home-gallery-photo {
    transition: none;
    animation: none;
  }

  .main-category-card,
  .main-category-card:hover,
  .main-category-card:focus-visible,
  .home-gallery-card,
  .home-gallery-card:hover {
    transform: none;
  }

  .category-showcase-card,
  .category-showcase-card:hover,
  .category-showcase-card:focus-visible {
    transform: none;
    filter: none;
  }
}
</style>
