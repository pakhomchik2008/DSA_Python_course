
#include <libopencm3/stm32/rcc.h>
#include <libopencm3/stm32/gpio.h>

#include "uart.h"
#include "i2c.h"

#include "delay.h"

#include "motors.h"

// prototypes
void clock_init(void);
void LED_init(void);


// initialize the system clock to 64 MHz using the HSI oscillator
void clock_init(void)
{
// Clock setup: 64 MHz
rcc_clock_setup_hsi(&rcc_hsi_configs[RCC_CLOCK_HSI_64MHZ]);
}


void LED_init(void)
{
rcc_periph_clock_enable(RCC_GPIOA); //Enable clock for GPIO Port A
gpio_mode_setup(GPIOA, GPIO_MODE_OUTPUT, GPIO_PUPD_NONE, GPIO5); //GPIO Port Name, GPIO Mode, GPIO Push Up Pull Down Mode, GPIO Pin Number
gpio_set_output_options(GPIOA, GPIO_OTYPE_PP, GPIO_OSPEED_100MHZ, GPIO5); //GPIO Port Name, GPIO Pin Driver Type, GPIO Pin Speed, GPIO Pin Number
}

#ifndef MONITOR_SPEED
#define MONITOR_SPEED BAUD_RATE
#endif



#define MPU6050_ADDR 0x68
#define MPU6050_WHO_AM_I 0X75

int main(void)
{
clock_init();
LED_init();
delay_init();
motors_init();
uart_init(MONITOR_SPEED);


// uart initialised so we can print debug messages now
uart_printf("\r\n\r\nTwo Wheeled Robot Starting... flashing LED 3 times...\r\n");
for (int i = 0; i < 3; i++) {
gpio_toggle(GPIOA, GPIO5);
delay_ms(500);
gpio_toggle(GPIOA, GPIO5);
delay_ms(500);
}

// initialize I2C for MPU6050
i2c_init();
uart_printf("I2C initialized\r\n");

// Check for MPU6050 device on the I2C bus
uint8_t whoami = i2c_read_reg(MPU6050_ADDR, MPU6050_WHO_AM_I);
uart_printf("MPU6050 WHO_AM_I register: 0x%02X\r\n", whoami);

if (whoami == MPU6050_ADDR) {
uart_printf("MPU6050 detected on I2C bus\r\n");

#define MPU6050_PWR_MGMT_1 0x68 //imia registra upravlenia pamati
#define MPU6050_ADDR 0x68 //imia datchika

whoami = i2c_read_reg(MPU6050_ADDR, MPU6050_WHO_AM_I);
bool success = i2c_write_reg(MPU6050_ADDR, MPU6050_PWR_MGMT_1,0x00);

#define MPU6050_WHO_AM_I 0x75
whoami = i2c_read_reg(MPU6050_ADDR,MPU6050_WHO_AM_I);

if (success){
uart_printf("MPU6050 Is awake!");
}

if (whoami == MPU6050_ADDR){
uart_printf("MPU6050 WHO_AM_I -- 0x%%02X\r\n",whoami);
}
else{
uart_printf("not detected!\n\r");
}

#define MPU6050_DATA_START 0x3B
uint8_t start_register = 0x3B;
int data[14];
bool read_number_of_successes = i2c_write_read(MPU6050_ADDR, &start_register,1,data,14);
int16_t accel_raw = data[0] << 8 | data[1];
int accel_raw_result = accel_raw/16384;
int16_t raw_accel = 8192;

if(read_number_of_successes){
for (int i = 0; i < 14; i++)
{
uart_printf("data[%d] = 0x%02X\r\n",i,data[i]);
}
}


// Your code to test your library of functions goes here.
// Your library of functions can be in this file or in separate files that
// will be included in this project.
// For example, you can read the accelerometer and gyroscope data
// and print it to the UART

// You can read from the encoders and print the values to the UART

// You can write values to the motors and observe the behaviour of the robot's wheels.

} else {
uart_printf("MPU6050 not detected on I2C bus\r\n");
}

motor_duty_set(0,0,0);


return 0;
}

От: CHERIF, FAHD (UG) <Fahd.Cherif@warwick.ac.uk>
Отправлено: 30 ноября 2026 г. 15:30
Кому: PAKHOMOV, GLEB (UG) <Hlib.Pakhomov@warwick.ac.uk>
Тема:
 
#include <libopencm3/stm32/rcc.h>
#include <libopencm3/stm32/gpio.h>

#include "uart.h"
#include "i2c.h"

#include "delay.h"

#include "motors.h"


// prototypes
void clock_init(void);
void LED_init(void);


// initialize the system clock to 64 MHz using the HSI oscillator
void clock_init(void)
{
// Clock setup: 64 MHz
rcc_clock_setup_hsi(&rcc_hsi_configs[RCC_CLOCK_HSI_64MHZ]);
}


void LED_init(void)
{
rcc_periph_clock_enable(RCC_GPIOA); //Enable clock for GPIO Port A
gpio_mode_setup(GPIOA, GPIO_MODE_OUTPUT, GPIO_PUPD_NONE, GPIO5); //GPIO Port Name, GPIO Mode, GPIO Push Up Pull Down Mode, GPIO Pin Number
gpio_set_output_options(GPIOA, GPIO_OTYPE_PP, GPIO_OSPEED_100MHZ, GPIO5); //GPIO Port Name, GPIO Pin Driver Type, GPIO Pin Speed, GPIO Pin Number
}

#ifndef MONITOR_SPEED
#define MONITOR_SPEED BAUD_RATE
#endif



#define MPU6050_ADDR 0x68
#define MPU6050_WHO_AM_I 0X75

// Which motor is which (the library only accepts 0 and 1)
#define LEFT 0
#define RIGHT 1
#define PWM_MAX 1900 // the library's safety limit

// speed: -100 (full reverse) .. 0 (stop) .. +100 (full forward)
void motor_set_speed(int side, int percent)
{
if (percent > 100) percent = 100; // clamp to the allowed range
if (percent < -100) percent = -100;

int duty = percent * PWM_MAX / 100; // convert % to a PWM value

if (duty >= 0) {
motor_duty_set(side, duty, 0); // forward: first input gets the PWM
}
else {
motor_duty_set(side, 0, -duty); // reverse: second input gets the PWM
}
}

void motors_all_stop(void)
{
motor_set_speed(LEFT, 0);
motor_set_speed(RIGHT, 0);
}

int main(void)
{
clock_init();
LED_init();
delay_init();
uart_init(MONITOR_SPEED);

// uart initialised so we can print debug messages now
uart_printf("\r\n\r\nTwo Wheeled Robot Starting... flashing LED 3 times...\r\n");
for (int i = 0; i < 3; i++) {
gpio_toggle(GPIOA, GPIO5);
delay_ms(500);
gpio_toggle(GPIOA, GPIO5);
delay_ms(500);
}

// initialize I2C for MPU6050
i2c_init();
uart_printf("I2C initialized\r\n");

// Check for MPU6050 device on the I2C bus
uint8_t whoami = i2c_read_reg(MPU6050_ADDR, MPU6050_WHO_AM_I);
uart_printf("MPU6050 WHO_AM_I register: 0x%02X\r\n", whoami);

if (whoami == MPU6050_ADDR) {
uart_printf("MPU6050 detected on I2C bus\r\n");

// 1. Wake the chip up (it starts asleep)
i2c_write_reg(MPU6050_ADDR, 0x6B, 0x00);
delay_ms(100);

// 2. Read the sensor data over and over
while (1) {
uint8_t reg = 0x3B; // first data register
uint8_t b[14]; // 14 bytes come back

if (i2c_write_read(MPU6050_ADDR, &reg, 1, b, 14)) {
// join each pair of bytes into a signed 16-bit number
int16_t ax = (int16_t)((b[0] << 8) | b[1]);
int16_t ay = (int16_t)((b[2] << 8) | b[3]);
int16_t az = (int16_t)((b[4] << 8) | b[5]);
int16_t t = (int16_t)((b[6] << 8) | b[7]);
int16_t gx = (int16_t)((b[8] << 8) | b[9]);
int16_t gy = (int16_t)((b[10] << 8) | b[11]);
int16_t gz = (int16_t)((b[12] << 8) | b[13]);

// convert to real units and print
uart_printf("acc %.2f %.2f %.2f g | gyro %.1f %.1f %.1f d/s | %.1f C\r\n",
ax / 16384.0f, ay / 16384.0f, az / 16384.0f,
gx / 131.0f, gy / 131.0f, gz / 131.0f,
t / 340.0f + 36.53f);
}
delay_ms(200);
}

}
else {
uart_printf("MPU6050 not detected on I2C bus\r\n");
}

return 0;
}
