% Clear environment
clear; clc; close all;

% Folder path
folder = fullfile('MATLAB Drive/distance_1.12');

% Filenames and corresponding labels for legend
fileNames = {
    'output_0.02_smaller.txt',    % +0.02 bigger
    'output_distance_0.02_away.txt',  % 0.02 away
    'output_0.02_bigger.txt',     % -0.02 smaller
    'output_distance_0.02_towards.txt' % 0.02 towards
};

% Legend labels
labels = {
    '$\gamma_r=+0.02$', ...
    '$\gamma_d=+0.02$', ...
    '$\gamma_r=-0.02$', ...
    '$\gamma_d=-0.02$'
};

% RGB colors: four clearly distinguishable colors
colorList = [
    0.0, 1.0, 0.0;    % green
    0, 0, 0;           % black
    0.5, 0, 0.5;       % purple
    1.0, 0.0, 0.0      % red
];

% === Figure size: same as previous eta=1.1 figure (pixels) ===
fig = figure('Color','w','Position',[100 100 800 520]); % [left bottom width height]

% Main axes
mainAx = axes('Position', [0.13, 0.15, 0.75, 0.75]);
hold(mainAx, 'on'); grid(mainAx, 'off');

% Axis labels (Helvetica, journal-compliant)
xlabel('$q$', 'FontSize', 15, 'FontWeight', 'bold', ...
    'FontName', 'Arial', 'Interpreter', 'latex');
ylabel('Transmission', 'FontSize', 15, 'FontWeight', 'bold', ...
    'FontName', 'Arial');

% Axes font
mainAx.FontSize = 15;
mainAx.FontName = 'Arial';

% Plot data
plotHandles = gobjects(length(fileNames), 1);
for i = 1:length(fileNames)
    filePath = fullfile(folder, fileNames{i});
    data = load(filePath);
    q = data(:,1);
    T = data(:,2) / 1000;

    plotHandles(i) = plot(mainAx, q, T, ...
        'LineStyle', '-', ...
        'LineWidth', 1, ...
        'Color', colorList(i,:), ...
        'Marker', 'none');
end

% Axis limits and ticks
mainAx.XLim = [0.672 0.743];
mainAx.YLim = [0 0.82];
mainAx.XTick = 0.64:0.02:0.78;
mainAx.YTick = 0:0.2:1.0;
mainAx.TickDir = 'out';
mainAx.Box = 'off';
mainAx.XMinorTick = 'on';
mainAx.YMinorTick = 'on';
mainAx.YRuler.MinorTickValues = 0:0.05:1.0;

% Top and right border (annotation lines)
axPos = mainAx.Position;
annotation('line', ...
    [axPos(1), axPos(1)+axPos(3)], ...
    [axPos(2)+axPos(4), axPos(2)+axPos(4)], ...
    'Color', 'k', 'LineWidth', 0.5);
annotation('line', ...
    [axPos(1)+axPos(3), axPos(1)+axPos(3)], ...
    [axPos(2), axPos(2)+axPos(4)], ...
    'Color', 'k', 'LineWidth', 0.5);

% Legend
lgd = legend(plotHandles, labels, ...
    'Interpreter', 'latex', ...
    'Units', 'normalized', ...
    'Position', [0.69, 0.69, 0.2, 0.2], ...
    'FontSize', 15, ...
    'FontName', 'Arial', ...
    'FontWeight', 'bold');
lgd.ItemTokenSize = [18,10];
legend boxoff;

% Text annotation (eta)
text(0.702, 0.78, '$\eta = 1.12$', ...
    'FontSize', 15, ...
    'FontName', 'Arial', ...
    'FontWeight', 'bold', ...
    'Interpreter', 'latex', ...
    'BackgroundColor', 'w', ...
    'EdgeColor', 'k', ...
    'Margin', 4);

% === Export ===
print(fig, '1.12.png', '-dpng', '-r600');
