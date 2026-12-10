set(dispatchers upstream pixel sliding approved current simple trial)
list(TRANSFORM dispatchers PREPEND "${DISPATCHER_DIR}/")
list(TRANSFORM dispatchers APPEND ".c")
idf_component_register(SRCS bench_policy.c ${dispatchers}
    PRIV_INCLUDE_DIRS "${ESP_NN_SOURCE}/src/pooling"
    PRIV_REQUIRES esp-nn esp_app_format esp_hw_support esp_driver_usb_serial_jtag esp_rom freertos soc)
set_source_files_properties(${dispatchers} PROPERTIES
    COMPILE_OPTIONS "-mlongcalls;-fno-unroll-loops;-O2;-Wno-unused-function;-Werror=vla")

if(BENCH_FINAL_ONLY)
    target_compile_definitions(${COMPONENT_LIB} PRIVATE BENCH_FINAL_ONLY=1)
endif()
