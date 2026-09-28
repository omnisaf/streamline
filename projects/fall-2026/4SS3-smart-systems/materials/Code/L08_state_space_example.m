%% L09 code for ME 4SS3 (S. A. Gadsden)
%% 1. Setting up the Workspace
clear; % Clears workspace
close all; % Closes figures
clc; % Clears command window
%% 2. Initializes Definitions and Parameters
T = 1e-3; % Defines sample rate
Tf = 1; % Defines final simulation time
t = 0:T:Tf; % Defines time vector
n = 3; % Defines number of states
m = 3; % Defines number of measurements
A = [1 T 0; 0 1 T; -557.02 -28.616 0.9418]; % System matrix
B = [0; 0; 557.02]; % Input gain matrix
C = eye(m); % Measurement matrix
u = randn(1,length(t)); % Defines initial random input
u = u./max(abs(u)); % Normalizes input between +/- 1
u(0.5/T:end) = u(0.5/T:end) + 1; % Superimoses step input
x = zeros(n,length(t)); % Initializes states
z = zeros(m,length(t)); % Initializes measurements
%% 3. Simulate Dynamics of the Linear System
for k = 1:length(t)-1 % Simulates dynamics (for loop)
    x(:,k+1) = A*x(:,k) + B*u(k); % Linear state space equation (discrete time)
    z(:,k+1) = C*x(:,k+1); % Linear measurement equation
end
%% 4. Plot the Results
figure; plot(t,u,'LineWidth',2); % Plots input
xlabel('Time (sec)'); ylabel('Input (rad/s)');
figure; plot(t,x(1,:),'LineWidth',2); % Plots state 1
xlabel('Time (sec)'); ylabel('Position (m)');
figure; plot(t,x(2,:),'LineWidth',2); % Plots state 2
xlabel('Time (sec)'); ylabel('Velocity (m/s)');
figure; plot(t,x(3,:),'LineWidth',2); % Plots state 3
xlabel('Time (sec)'); ylabel('Acceleration (m/s^2)');