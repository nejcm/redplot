// Virtual pointer for a wlroots compositor (wlr-virtual-pointer-unstable-v1): moves to each "x y" line on stdin, in output pixels, and presses the left button for each "click" line.
// Build: clang -O1 -Wall -o build/vptr tools/vptr.c -lwayland-client
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <wayland-client.h>

static const struct wl_interface pointer_iface;
static const struct wl_interface *create_types[] = { &wl_seat_interface, &pointer_iface };
static const struct wl_interface *nulls[5] = { 0 };
static const struct wl_message manager_requests[] = {
    { "create_virtual_pointer", "?on", create_types },
    { "destroy", "", nulls },
};
static const struct wl_interface manager_iface = { "zwlr_virtual_pointer_manager_v1", 1, 2, manager_requests, 0, NULL };
static const struct wl_message pointer_requests[] = {
    { "motion", "uff", nulls },
    { "motion_absolute", "uuuuu", nulls },
    { "button", "uuu", nulls },
    { "axis", "uuf", nulls },
    { "frame", "", nulls },
};
static const struct wl_interface pointer_iface = { "zwlr_virtual_pointer_v1", 1, 5, pointer_requests, 0, NULL };

static struct wl_proxy *manager;

static void global(void *data, struct wl_registry *r, uint32_t name, const char *iface, uint32_t version) {
    if (strcmp(iface, "zwlr_virtual_pointer_manager_v1") == 0)
        manager = wl_registry_bind(r, name, &manager_iface, 1);
}
static void global_remove(void *data, struct wl_registry *r, uint32_t name) {}
static const struct wl_registry_listener listener = { global, global_remove };

static uint32_t now_ms(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (uint32_t)(ts.tv_sec * 1000 + ts.tv_nsec / 1000000);
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: vptr <width> <height>\n"); return 2; }
    uint32_t w = (uint32_t)atoi(argv[1]), h = (uint32_t)atoi(argv[2]);
    struct wl_display *d = wl_display_connect(NULL);
    if (!d) { fprintf(stderr, "vptr: no Wayland display\n"); return 1; }
    struct wl_registry *reg = wl_display_get_registry(d);
    wl_registry_add_listener(reg, &listener, NULL);
    wl_display_roundtrip(d);
    if (!manager) { fprintf(stderr, "vptr: compositor has no virtual pointer protocol\n"); return 1; }
    struct wl_proxy *p = wl_proxy_marshal_flags(manager, 0, &pointer_iface, 1, 0, NULL, NULL);
    wl_display_roundtrip(d);
    char line[64];
    while (fgets(line, sizeof line, stdin)) {
        unsigned x, y;
        if (strcmp(line, "click\n") == 0) {
            for (uint32_t down = 2; down-- > 0;) {
                wl_proxy_marshal_flags(p, 2, NULL, 1, 0, now_ms(), 0x110u /* BTN_LEFT */, down);
                wl_proxy_marshal_flags(p, 4, NULL, 1, 0);
            }
        } else if (sscanf(line, "%u %u", &x, &y) == 2) {
            wl_proxy_marshal_flags(p, 1, NULL, 1, 0, now_ms(), x, y, w, h);
            wl_proxy_marshal_flags(p, 4, NULL, 1, 0);
        } else {
            break;
        }
        wl_display_roundtrip(d);
    }
    return 0;
}
